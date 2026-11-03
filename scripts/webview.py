"""Webview do painel: mostra páginas de documentação dentro da aplicação.

Muitos sites proíbem ser exibidos dentro de outra página (X-Frame-Options), então
o painel busca a página e a entrega "limpa":

- só sites da lista SITES_PERMITIDOS (os usados na referência) — nada de proxy aberto;
- sem <script>, <iframe> e afins; a resposta vai com CSP `sandbox`, então mesmo que
  sobre algum script ele não roda e não enxerga o painel;
- <base href> aponta para o site original (CSS e imagens carregam de lá);
- links para sites permitidos continuam dentro da webview; os outros abrem no navegador.
"""

import html
import json
import re
import urllib.error
import urllib.request
from urllib.parse import quote, urljoin, urlparse

SITES_PERMITIDOS = {
    "w3schools.com", "www.w3schools.com",
    "sqlite.org", "www.sqlite.org",
    "kimballgroup.com", "www.kimballgroup.com",
    "en.wikipedia.org", "pt.wikipedia.org",
    "sqlitebrowser.org",
}
TAMANHO_MAXIMO = 4_000_000
TIMEOUT_S = 10
_cache: dict[str, str] = {}

_PERIGOSAS = re.compile(r"<(script|iframe|object|embed|noscript)\b.*?</\1\s*>|<(script|iframe|object|embed)\b[^>]*/?>",
                        re.I | re.S)
_EVENTOS = re.compile(r"\son\w+\s*=\s*(\"[^\"]*\"|'[^']*'|[^\s>]+)", re.I)
_LINK = re.compile(r"(<a\b[^>]*?\bhref\s*=\s*)([\"'])(.*?)\2", re.I | re.S)
_EDITOR_ONLINE = re.compile(r"/(trysql|tryit|tryhtml)\w*\.asp$", re.I)
_META_REFRESH = re.compile(r"<meta[^>]+http-equiv\s*=\s*[\"']?refresh[^>]*>", re.I)


def permitido(url: str) -> bool:
    p = urlparse(url)
    return p.scheme == "https" and (p.hostname or "") in SITES_PERMITIDOS


# Único script que roda na webview (com nonce; o CSP bloqueia qualquer outro). Ele só
# avisa o painel quando a página carregou e quando um link vai trocar de página, para
# os botões de página anterior/próxima e o carregamento funcionarem.
_AVISO = """<script nonce="{nonce}">(function(){{
var u={url};
function m(t,d){{try{{parent.postMessage({{webview:t,url:u,destino:d||null,titulo:document.title}},"*")}}catch(e){{}}}}
addEventListener("DOMContentLoaded",function(){{m("carregou")}});
addEventListener("click",function(e){{
var a=e.target&&e.target.closest&&e.target.closest("a[href]");
if(!a||e.defaultPrevented||a.target==="_blank"||e.ctrlKey||e.metaKey||e.shiftKey)return;
var i=a.href.indexOf("/webview?url=");if(i<0)return;
var d=decodeURIComponent(a.href.slice(i+13).split("#")[0]);
if(d!==u)m("saindo",d);
}},true);
}})();</script>"""


def preparar(conteudo: str, url: str, base_webview: str, nonce: str | None = None) -> str:
    """Limpa o HTML e reescreve os links. `base_webview` = 'http://127.0.0.1:8765/webview?url='.

    Com `nonce`, injeta o script de aviso (ver `_AVISO`)."""
    conteudo = _PERIGOSAS.sub("", conteudo)
    conteudo = _META_REFRESH.sub("", conteudo)
    conteudo = _EVENTOS.sub("", conteudo)

    def trocar(m: re.Match) -> str:
        antes, aspas, href = m.group(1), m.group(2), html.unescape(m.group(3).strip())
        if href.startswith("#"):
            return m.group(0)  # âncora na própria página: deixa o navegador rolar
        absoluto = urljoin(url, href)
        if _EDITOR_ONLINE.search(urlparse(absoluto).path):   # "Try it Yourself": precisa de JavaScript
            return f'{antes}{aspas}{html.escape(absoluto, quote=True)}{aspas} target="_blank" rel="noopener"'
        if permitido(absoluto):
            pagina, _, frag = absoluto.partition("#")
            novo = base_webview + quote(pagina, safe="") + (f"#{frag}" if frag else "")
            return f'{antes}{aspas}{html.escape(novo, quote=True)}{aspas} target="_self"'
        if urlparse(absoluto).scheme in ("http", "https"):
            return f'{antes}{aspas}{html.escape(absoluto, quote=True)}{aspas} target="_blank" rel="noopener"'
        return f"{antes}{aspas}#{aspas}"  # javascript:, mailto: etc. viram nada

    conteudo = _LINK.sub(trocar, conteudo)
    base = f'<base href="{html.escape(url, quote=True)}">'
    if nonce:
        pagina = json.dumps(url.partition("#")[0]).replace("<", "\\u003c")
        base += _AVISO.format(nonce=nonce, url=pagina)
    if re.search(r"<head[^>]*>", conteudo, re.I):
        conteudo = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + base, conteudo, count=1, flags=re.I)
    else:
        conteudo = base + conteudo
    return conteudo


def buscar(url: str) -> str:
    """Baixa a página (com cache em memória). Levanta ValueError com mensagem legível."""
    if not permitido(url):
        raise ValueError("Este site não está na lista da webview. Abra no navegador.")
    pagina = url.partition("#")[0]
    if pagina in _cache:
        return _cache[pagina]
    req = urllib.request.Request(pagina, headers={"User-Agent": "sql-learning-painel/1.0",
                                                  "Accept": "text/html"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
            tipo = r.headers.get("Content-Type", "")
            if "html" not in tipo:
                raise ValueError("A página não é HTML. Abra no navegador.")
            if not permitido(r.geturl()):
                raise ValueError("A página redirecionou para um site fora da lista. Abra no navegador.")
            dados = r.read(TAMANHO_MAXIMO + 1)
            charset = r.headers.get_content_charset() or "utf-8"
    except urllib.error.URLError as e:
        raise ValueError(f"Não consegui baixar a página ({e.reason}). Você está sem internet?") from e
    except TimeoutError as e:
        raise ValueError("A página demorou demais para responder.") from e
    if len(dados) > TAMANHO_MAXIMO:
        raise ValueError("A página é grande demais para a webview. Abra no navegador.")
    texto = dados.decode(charset, errors="replace")
    _cache[pagina] = texto
    return texto


def pagina_de_erro(mensagem: str, url: str) -> str:
    return f"""<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8">
<body style="font:15px/1.5 system-ui,sans-serif;padding:32px;color:#4A5568">
<p><strong>Não deu para mostrar esta página aqui.</strong></p><p>{html.escape(mensagem)}</p>
<p><a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener">Abrir no navegador</a></p></body></html>"""
