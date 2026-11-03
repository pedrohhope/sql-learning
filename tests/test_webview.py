"""Webview do painel: só sites da lista, sem scripts, links reescritos para continuar dentro dela."""
import io
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pytest

from scripts import webview
from scripts.painel import Painel, make_handler

BASE = "http://127.0.0.1:8765/webview?url="
URL = "https://www.sqlite.org/windowfunctions.html"
PAGINA = """<html><head><title>x</title><script>alert(1)</script></head><body>
<a href="lang_select.html#from">SELECT</a> <a href="https://example.com/fora">fora</a>
<a href="javascript:alert(2)">js</a> <a href="#frame">frame</a>
<p onclick="alert(3)">texto</p><iframe src="https://evil.test"></iframe>
<meta http-equiv="refresh" content="0;url=https://evil.test"></body></html>"""


@pytest.mark.parametrize("url, ok", [
    ("https://www.sqlite.org/lang_select.html", True),
    ("https://sqlite.org/cli.html", True),
    ("https://pt.wikipedia.org/wiki/SQL", True),
    ("https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/", True),
    ("https://www.w3schools.com/sql/sql_join_inner.asp", True),
    ("https://w3schools.com/sql/", True),
    ("https://www.w3schools.com.evil.test/sql/", False),
    ("http://www.sqlite.org/lang_select.html", False),   # só https
    ("https://sqlite.org.evil.test/", False),
    ("https://example.com/", False),
    ("file:///etc/passwd", False),
    ("https://127.0.0.1:8765/", False),
])
def test_lista_de_sites(url, ok):
    assert webview.permitido(url) is ok


def test_preparar_remove_scripts_e_eventos():
    saida = webview.preparar(PAGINA, URL, BASE)
    for proibido in ("<script", "alert(1)", "onclick", "<iframe", "http-equiv"):
        assert proibido not in saida.lower()
    assert "javascript:" not in saida
    assert "texto" in saida


def test_preparar_reescreve_links():
    saida = webview.preparar(PAGINA, URL, BASE)
    # link relativo de site permitido continua na webview, com âncora preservada
    assert 'href="' + BASE + 'https%3A%2F%2Fwww.sqlite.org%2Flang_select.html#from" target="_self"' in saida
    # site fora da lista abre no navegador
    assert 'href="https://example.com/fora" target="_blank"' in saida
    # âncora da própria página fica como está
    assert 'href="#frame"' in saida
    assert f'<head><base href="{URL}">' in saida


def test_buscar_recusa_site_fora_da_lista():
    with pytest.raises(ValueError, match="lista"):
        webview.buscar("https://example.com/")


class _Resposta(io.BytesIO):
    def __init__(self, corpo, tipo="text/html; charset=utf-8", final=URL):
        super().__init__(corpo)
        from email.message import Message
        self.headers = Message(); self.headers["Content-Type"] = tipo
        self._final = final
    def geturl(self): return self._final
    def __enter__(self): return self
    def __exit__(self, *a): self.close()


def test_buscar_com_internet_simulada(monkeypatch):
    webview._cache.clear()
    chamadas = []
    def falso(req, timeout):
        chamadas.append(req.full_url)
        return _Resposta(PAGINA.encode())
    monkeypatch.setattr(urllib.request, "urlopen", falso)
    assert "SELECT" in webview.buscar(URL + "#frame")
    webview.buscar(URL)                       # segunda vez vem do cache
    assert chamadas == [URL]


def test_buscar_recusa_redirecionamento_para_fora(monkeypatch):
    webview._cache.clear()
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda req, timeout: _Resposta(b"<html></html>", final="https://evil.test/"))
    with pytest.raises(ValueError, match="redirecionou"):
        webview.buscar(URL)


def test_buscar_recusa_o_que_nao_e_html(monkeypatch):
    webview._cache.clear()
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda req, timeout: _Resposta(b"%PDF", tipo="application/pdf"))
    with pytest.raises(ValueError, match="HTML"):
        webview.buscar(URL)


def test_sem_internet_vira_mensagem(monkeypatch):
    webview._cache.clear()
    def falha(req, timeout): raise urllib.error.URLError("sem rede")
    monkeypatch.setattr(urllib.request, "urlopen", falha)
    with pytest.raises(ValueError, match="internet"):
        webview.buscar(URL)


@pytest.fixture
def servidor(monkeypatch):
    from pathlib import Path
    monkeypatch.setattr(webview, "buscar",
                        lambda url: PAGINA if webview.permitido(url) else (_ for _ in ()).throw(ValueError("fora da lista")))
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(Painel(Path(__file__).resolve().parents[1])))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown(); server.server_close()


def test_preparar_com_nonce_injeta_so_o_aviso():
    saida = webview.preparar(PAGINA, URL, BASE, nonce="abc123")
    assert saida.count("<script") == 1
    assert '<script nonce="abc123">' in saida
    assert 'var u="https://www.sqlite.org/windowfunctions.html"' in saida
    assert "postMessage" in saida and "alert(1)" not in saida


def test_aviso_nao_quebra_com_url_maliciosa():
    saida = webview.preparar("<head></head>", "https://www.sqlite.org/a</script><script>x()", BASE, nonce="n")
    assert saida.count("<script") == 1 and "</script><script>" not in saida


def test_rota_webview(servidor):
    with urllib.request.urlopen(servidor + "/webview?url=" + urllib.request.quote(URL, safe="")) as r:
        corpo = r.read().decode()
        csp = r.headers["Content-Security-Policy"]
    assert csp.startswith("sandbox allow-scripts ") and "allow-same-origin" not in csp
    nonce = csp.split("'nonce-")[1].split("'")[0]
    assert f'<script nonce="{nonce}">' in corpo and corpo.count("<script") == 1
    assert "alert(1)" not in corpo and "/webview?url=" in corpo


def test_nonce_muda_a_cada_pagina(servidor):
    url = servidor + "/webview?url=" + urllib.request.quote(URL, safe="")
    um = urllib.request.urlopen(url).headers["Content-Security-Policy"]
    dois = urllib.request.urlopen(url).headers["Content-Security-Policy"]
    assert um != dois


def test_rota_webview_fora_da_lista_da_502(servidor):
    with pytest.raises(urllib.error.HTTPError) as e:
        urllib.request.urlopen(servidor + "/webview?url=https%3A%2F%2Fexample.com%2F")
    assert e.value.code == 502
    assert "Abrir no navegador" in e.value.read().decode()


def test_link_da_referencia_aberto_direto_cai_no_painel(servidor):
    # o README aponta para ../../../docs/referencia-sql.md#...; aberto no painel, vira o próprio painel
    html = urllib.request.urlopen(servidor + "/docs/referencia-sql.md").read().decode()
    assert "<textarea" in html


def test_try_it_yourself_do_w3schools_abre_no_navegador():
    pagina = ('<head></head><a href="trysql.asp?filename=trysql_select_all">Try it Yourself</a> '
              '<a href="sql_join_left.asp">LEFT JOIN</a>')
    saida = webview.preparar(pagina, "https://www.w3schools.com/sql/sql_join_inner.asp", BASE)
    assert 'href="https://www.w3schools.com/sql/trysql.asp?filename=trysql_select_all" target="_blank"' in saida
    assert BASE + "https%3A%2F%2Fwww.w3schools.com%2Fsql%2Fsql_join_left.asp" in saida   # o resto continua na webview


def test_todo_link_externo_da_referencia_abre_na_webview():
    """Se um link novo da referência for de um site fora da lista, ele sairia do painel."""
    import pathlib
    import re
    from urllib.parse import urlparse
    md = (pathlib.Path(__file__).resolve().parents[1] / "docs" / "referencia-sql.md").read_text(encoding="utf-8")
    fora = sorted({u for u in re.findall(r"\]\((https?://[^)\s]+)\)", md) if not webview.permitido(u)})
    assert not fora, "Adicione o site a SITES_PERMITIDOS (webview.py) ou troque o link: " + ", ".join(fora)


def test_referencia_prefere_w3schools_e_so_usa_sqlite_onde_ele_nao_cobre():
    import pathlib
    import re
    md = (pathlib.Path(__file__).resolve().parents[1] / "docs" / "referencia-sql.md").read_text(encoding="utf-8")
    secoes = re.split(r"^## ", md, flags=re.M)[1:]
    com_sqlite = {s.splitlines()[0] for s in secoes
                  if re.search(r"^Documentação:.*?(?=\n\n)", s, re.M | re.S) and
                  "sqlite.org" in re.search(r"^Documentação:.*?(?=\n\n)", s, re.M | re.S).group(0)}
    # assuntos que o W3Schools não tem
    assert com_sqlite == {"CROSS JOIN", "Datas: DATE, STRFTIME e JULIANDAY", "Subqueries e EXISTS", "WITH (CTE)",
                          "WITH RECURSIVE", "ROW_NUMBER, RANK e DENSE_RANK", "Agregações com OVER",
                          "LAG e LEAD", "NTILE"}
