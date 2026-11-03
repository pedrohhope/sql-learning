import json
import pathlib
import shutil
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pytest

from scripts.painel import Painel, make_handler

ROOT = pathlib.Path(__file__).parent.parent
CHALLENGE = "01_select_basico/10_contagem_simples"


@pytest.fixture
def copia(tmp_path):
    """Cópia mínima do projeto: o painel escreve em answer.sql e não pode mexer no real."""
    shutil.copytree(ROOT / "data" / "loja", tmp_path / "data" / "loja")
    dst = tmp_path / "challenges" / CHALLENGE
    shutil.copytree(ROOT / "challenges" / CHALLENGE, dst)
    (dst / "answer.sql").write_text("-- escreva sua query aqui\n", encoding="utf-8")
    return tmp_path


CERTA = "SELECT COUNT(*) AS total_produtos FROM products"


def test_lista_mostra_desafio_pendente_e_pontos(copia):
    data = Painel(copia).list_challenges()

    assert [d["id"] for d in data["desafios"]] == [CHALLENGE]
    assert data["desafios"][0]["situacao"] == "pendente"
    assert data["pontos"] == 0 and data["total"] == 10


def test_query_certa_e_reconhecida(copia):
    r = Painel(copia).run(CHALLENGE, CERTA)

    assert r["status"] == "certo"
    assert r["linhas"] == [{"total_produtos": 20}]


def test_query_errada_traz_dicas(copia):
    r = Painel(copia).run(CHALLENGE, "SELECT COUNT(*) AS total_produtos FROM products WHERE price > 100")

    assert r["status"] == "errado"
    assert r["marcas"] == ["sobra"] and r["faltando"] == [0]
    assert r["dicas"]


def test_coluna_com_nome_errado_vira_dica(copia):
    r = Painel(copia).run(CHALLENGE, "SELECT COUNT(*) AS qtd FROM products")

    assert any("total_produtos" in d for d in r["dicas"])


def test_erro_de_sql_e_query_vazia(copia):
    painel = Painel(copia)

    assert painel.run(CHALLENGE, "SELEC nada")["status"] == "erro"
    assert painel.run(CHALLENGE, "-- só comentário")["status"] == "vazio"


def test_query_do_aluno_nao_altera_o_banco_das_proximas(copia):
    painel = Painel(copia)
    painel.run(CHALLENGE, "DELETE FROM products")

    assert painel.run(CHALLENGE, CERTA)["status"] == "certo"


def test_salvar_so_aceita_resposta_certa(copia):
    painel = Painel(copia)
    answer = copia / "challenges" / CHALLENGE / "answer.sql"

    errado = painel.save(CHALLENGE, "SELECT 1 AS total_produtos")
    assert errado["salvo"] is False
    assert answer.read_text(encoding="utf-8") == "-- escreva sua query aqui\n"

    certo = painel.save(CHALLENGE, CERTA)
    assert certo["salvo"] is True
    assert answer.read_text(encoding="utf-8") == CERTA + "\n"
    assert any(cmd.startswith("git commit") for cmd in certo["git"])
    assert painel.list_challenges()["desafios"][0]["situacao"] == "concluido"


def test_caminho_dos_dados_conta_linhas_por_etapa(copia):
    r = Painel(copia).path(CHALLENGE, "SELECT COUNT(*) AS total_produtos FROM products WHERE price > 100")

    assert [(e["tipo"], e["linhas"]) for e in r["etapas"]] == [("from", 20), ("where", 10), ("select", 1)]
    assert r["etapas"][-1]["final"] is True
    assert len(r["etapas"][0]["amostra"]) <= 6


def test_tema_padrao_e_escuro_e_fica_salvo_em_arquivo(copia):
    painel = Painel(copia)
    assert painel.get_prefs() == {"tema": "escuro"}

    painel.set_prefs({"tema": "claro"})

    assert Painel(copia).get_prefs() == {"tema": "claro"}  # outra instância lê do arquivo
    assert json.loads((copia / ".painel.json").read_text(encoding="utf-8"))["tema"] == "claro"


def test_tema_invalido_e_recusado(copia):
    with pytest.raises(ValueError):
        Painel(copia).set_prefs({"tema": "roxo"})


def test_id_fora_da_lista_e_recusado(copia):
    with pytest.raises(KeyError):
        Painel(copia).run("../../etc/passwd", CERTA)


def test_servidor_http_responde(copia):
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(Painel(copia)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    try:
        html = urllib.request.urlopen(base + "/").read().decode("utf-8")
        assert "<textarea" in html

        lista = json.loads(urllib.request.urlopen(base + "/api/desafios").read())
        assert lista["desafios"][0]["id"] == CHALLENGE

        req = urllib.request.Request(base + "/api/rodar", method="POST",
                                     data=json.dumps({"id": CHALLENGE, "sql": CERTA}).encode(),
                                     headers={"Content-Type": "application/json"})
        assert json.loads(urllib.request.urlopen(req).read())["status"] == "certo"

        req = urllib.request.Request(base + "/api/preferencias", method="POST",
                                     data=json.dumps({"tema": "claro"}).encode(),
                                     headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req)
        assert json.loads(urllib.request.urlopen(base + "/api/preferencias").read()) == {"tema": "claro"}
    finally:
        server.shutdown()
        server.server_close()


def test_resposta_ja_salva_vai_direto_para_o_git(copia):
    painel = Painel(copia)
    assert "ja_salvo" not in painel.run(CHALLENGE, CERTA)          # ainda não salvou
    painel.save(CHALLENGE, CERTA)
    r = painel.run(CHALLENGE, "  " + CERTA + "  \n")                 # mesma query, espaços diferentes
    assert r["status"] == "certo" and r["ja_salvo"] is True
    assert r["arquivo"].endswith("10_contagem_simples/answer.sql") and r["git"][0] == "git checkout main"


def test_ja_salvo_ignora_crlf_do_windows(copia):
    arquivo = copia / "challenges" / CHALLENGE / "answer.sql"
    arquivo.write_bytes(("SELECT COUNT(*) AS total_produtos\r\nFROM products\r\n").encode())
    r = Painel(copia).run(CHALLENGE, "SELECT COUNT(*) AS total_produtos\nFROM products")
    assert r.get("ja_salvo") is True


def test_outra_query_certa_ainda_pode_ser_salva(copia):
    painel = Painel(copia)
    painel.save(CHALLENGE, CERTA)
    r = painel.run(CHALLENGE, "SELECT COUNT(id) AS total_produtos FROM products")
    assert r["status"] == "certo" and "ja_salvo" not in r


def test_biblioteca_do_tour_e_servida_localmente(copia):
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(Painel(copia)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    try:
        with urllib.request.urlopen(base + "/vendor/driver.js.iife.js") as r:
            assert "javascript" in r.headers["Content-Type"] and b"driver" in r.read()
        with urllib.request.urlopen(base + "/vendor/driver.css") as r:
            assert "text/css" in r.headers["Content-Type"]
        for ruim in ("/vendor/../painel.py", "/vendor/outro.js", "/vendor/sub/driver.css"):
            with pytest.raises(urllib.error.HTTPError) as e:
                urllib.request.urlopen(base + ruim)
            assert e.value.code == 404
        html = urllib.request.urlopen(base + "/").read().decode()
        assert 'src="/vendor/driver.js.iife.js"' in html and 'href="/vendor/driver.css"' in html
    finally:
        server.shutdown(); server.server_close()
