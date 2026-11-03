"""Painel no navegador para resolver os desafios.

Uso:
    python scripts/painel.py            # abre http://127.0.0.1:8765
    python scripts/painel.py --porta 9000 --sem-navegador

O painel lista os desafios (com os concluídos marcados), mostra o enunciado e as
tabelas do banco, roda a sua query e compara com o resultado esperado. Quando a
query está certa, grava o `answer.sql` do desafio — o commit e o push continuam
com você (é parte do treino de Git).

Só usa a biblioteca padrão do Python e só aceita conexões da própria máquina.
"""

import argparse
import json
import os
import pathlib
import re
import secrets
import socket
import sqlite3
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts import webview  # noqa: E402
from scripts.caminho import etapas  # noqa: E402
from scripts.progresso import LEVELS, level_for_points  # noqa: E402
from scripts import desempenho  # noqa: E402
from support.runner import _normalize_row, _row_sort_key, assert_same_result, run_query  # noqa: E402

HTML_FILE = pathlib.Path(__file__).with_name("painel.html")
VENDOR_DIR = pathlib.Path(__file__).resolve().parent / "vendor"
# bibliotecas guardadas no repositório (o painel funciona sem internet)
VENDOR = {"driver.js.iife.js": "text/javascript; charset=utf-8", "driver.css": "text/css; charset=utf-8"}
QUERY_TIMEOUT_S = 5.0
MAX_ROWS_SHOWN = 500
AMOSTRA = 6  # linhas de exemplo por etapa no "caminho dos dados"
PLACEHOLDER = "-- escreva sua query aqui\n"
PREFS_FILE = ".painel.json"  # preferências locais do painel (fora do git)
TEMAS = ("escuro", "claro")
PREFS_PADRAO = {"tema": "escuro"}


def _strip_sql_comments(sql: str) -> str:
    sql = re.sub(r"/\*.*?\*/", "", sql, flags=re.S)
    return "\n".join(line.split("--", 1)[0] for line in sql.splitlines()).strip()


class Painel:
    """Lógica do painel, separada do HTTP para poder ser testada."""

    def __init__(self, root: pathlib.Path = ROOT):
        self.root = pathlib.Path(root)
        self.challenges_dir = self.root / "challenges"
        self._templates: dict[str, sqlite3.Connection] = {}
        self._lock = threading.Lock()

    # ------------------------------------------------------------ bancos
    def _template(self, domain: str) -> sqlite3.Connection:
        with self._lock:
            if domain not in self._templates:
                d = self.root / "data" / domain
                conn = sqlite3.connect(":memory:", check_same_thread=False)
                conn.executescript((d / "schema.sql").read_text(encoding="utf-8"))
                conn.executescript((d / "seed.sql").read_text(encoding="utf-8"))
                self._templates[domain] = conn
            return self._templates[domain]

    def _fresh_db(self, domain: str) -> sqlite3.Connection:
        """Cópia nova do banco: a query do aluno nunca altera os dados de outra execução."""
        conn = sqlite3.connect(":memory:")
        template = self._template(domain)
        with self._lock:
            template.backup(conn)
        deadline = time.monotonic() + QUERY_TIMEOUT_S
        conn.set_progress_handler(lambda: 1 if time.monotonic() > deadline else 0, 10_000)
        return conn

    # -------------------------------------------------------- desafios
    def _challenge_dirs(self) -> list[pathlib.Path]:
        return sorted(p.parent for p in self.challenges_dir.glob("*/*/meta.json"))

    def _resolve(self, challenge_id: str) -> pathlib.Path:
        valid = {f"{d.parent.name}/{d.name}": d for d in self._challenge_dirs()}
        if challenge_id not in valid:
            raise KeyError(f"Desafio não encontrado: {challenge_id}")
        return valid[challenge_id]

    @staticmethod
    def _title(readme: str, fallback: str) -> str:
        first = readme.strip().splitlines()[0] if readme.strip() else ""
        m = re.match(r"#\s*Desafio\s+\d+\s*[—-]\s*(.+)", first)
        return m.group(1).strip() if m else first.lstrip("# ").strip() or fallback

    def _info(self, d: pathlib.Path) -> dict:
        meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        readme = (d / "README.md").read_text(encoding="utf-8") if (d / "README.md").exists() else ""
        test_src = (d / "test_answer.py").read_text(encoding="utf-8")
        return {
            "id": f"{d.parent.name}/{d.name}",
            "modulo": d.parent.name,
            "slug": d.name,
            "numero": d.name.split("_", 1)[0],
            "titulo": self._title(readme, d.name),
            "dificuldade": meta["difficulty"],
            "pontos": meta["points"],
            "dominio": meta["domain"],
            "ordenado": "ordered=True" in test_src,
        }

    def _check(self, d: pathlib.Path, info: dict, sql: str) -> dict:
        expected = json.loads((d / "expected_output.json").read_text(encoding="utf-8"))
        if not _strip_sql_comments(sql):
            return {"status": "vazio", "erro": "Escreva uma query antes de rodar."}
        conn = self._fresh_db(info["dominio"])
        try:
            rows = run_query(conn, sql)
        except sqlite3.Error as e:
            msg = str(e)
            if "interrupted" in msg:
                msg = f"A query passou de {QUERY_TIMEOUT_S:.0f} s e foi interrompida (CTE recursiva sem fim?)."
            return {"status": "erro", "erro": msg}
        except Exception as e:  # noqa: BLE001 - o aluno precisa ver qualquer erro
            return {"status": "erro", "erro": f"{type(e).__name__}: {e}"}
        finally:
            conn.close()
        try:
            assert_same_result(rows, expected, ordered=info["ordenado"])
            correct = True
        except AssertionError:
            correct = False
        return {"status": "certo" if correct else "errado", "linhas": rows, "esperado": expected}

    def list_challenges(self) -> dict:
        items, total, earned = [], 0, 0
        for d in self._challenge_dirs():
            info = self._info(d)
            answer = (d / "answer.sql").read_text(encoding="utf-8") if (d / "answer.sql").exists() else ""
            if not _strip_sql_comments(answer):
                info["situacao"] = "pendente"
            else:
                info["situacao"] = "concluido" if self._check(d, info, answer)["status"] == "certo" else "em_andamento"
            total += info["pontos"]
            if info["situacao"] == "concluido":
                earned += info["pontos"]
            items.append(info)
        level_number, level_name = level_for_points(earned)
        return {"desafios": items, "pontos": earned, "total": total,
                "nivel": {"numero": level_number, "nome": level_name, "de": len(LEVELS)}}

    def get_challenge(self, challenge_id: str) -> dict:
        d = self._resolve(challenge_id)
        info = self._info(d)
        info["readme"] = (d / "README.md").read_text(encoding="utf-8")
        info["answer"] = (d / "answer.sql").read_text(encoding="utf-8")
        info["tabelas"] = self.schema(info["dominio"])
        return info

    def reference(self) -> dict:
        f = self.root / "docs" / "referencia-sql.md"
        if not f.is_file():
            raise KeyError("A referência docs/referencia-sql.md não foi encontrada.")
        return {"markdown": f.read_text(encoding="utf-8")}

    def schema(self, domain: str) -> list[dict]:
        if not (self.root / "data" / domain / "schema.sql").is_file():
            raise KeyError(f"Banco não encontrado: {domain}")
        conn = self._template(domain)
        with self._lock:
            tables = [r[0] for r in conn.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY rowid")]
            out = []
            for t in tables:
                cols = [{"nome": c[1], "tipo": c[2], "pk": bool(c[5])}
                        for c in conn.execute(f"PRAGMA table_info({t})")]
                count = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                out.append({"nome": t, "colunas": cols, "linhas": count})
        return out

    # ------------------------------------------------------ preferências
    def get_prefs(self) -> dict:
        prefs = dict(PREFS_PADRAO)
        try:
            salvas = json.loads((self.root / PREFS_FILE).read_text(encoding="utf-8"))
            if salvas.get("tema") in TEMAS:
                prefs["tema"] = salvas["tema"]
        except (OSError, ValueError, AttributeError):
            pass
        return prefs

    def set_prefs(self, data: dict) -> dict:
        tema = data.get("tema")
        if tema not in TEMAS:
            raise ValueError(f"Tema inválido: {tema!r}. Use um de: {', '.join(TEMAS)}.")
        prefs = {**self.get_prefs(), "tema": tema}
        (self.root / PREFS_FILE).write_text(json.dumps(prefs, indent=2) + "\n", encoding="utf-8")
        return prefs

    # ------------------------------------------------------------- ações
    def run(self, challenge_id: str, sql: str) -> dict:
        d = self._resolve(challenge_id)
        info = self._info(d)
        res = self._check(d, info, sql)
        if res["status"] not in ("certo", "errado"):
            return res
        saida = self._explain(res, info["ordenado"])
        saida["desempenho"] = self._desempenho(info, sql)
        arquivo = d / "answer.sql"
        if res["status"] == "certo" and arquivo.exists() and self._mesma_query(arquivo.read_text(encoding="utf-8"), sql):
            saida["ja_salvo"] = True                 # nada para salvar: mostra direto o passo do git
            saida.update(self._git(info))
        return saida

    def _desempenho(self, info: dict, sql: str) -> dict:
        """Tempo e instruções da query do aluno x gabarito. Só informativo."""
        abrir = lambda: self._fresh_db(info["dominio"])  # noqa: E731
        try:
            sua = desempenho.medir(abrir, sql)
        except sqlite3.Error:
            return {"sua": None, "gabarito": None,
                    "aviso": "Não deu para medir: a query demorou demais quando contada passo a passo."}
        gabarito = None
        ref = desempenho.carregar().get(info["id"])
        arquivo = self.root / "solutions" / info["modulo"] / f"{info['slug']}.sql"
        if arquivo.is_file():                       # máquina do mentor: mede de verdade
            gabarito = {**desempenho.medir(abrir, arquivo.read_text(encoding="utf-8")), "fonte": "medido"}
        elif ref:
            # sem o gabarito aqui: instruções vêm do arquivo; o tempo é estimado na proporção
            estimado = sua["ms"] * ref / sua["instrucoes"] if sua["instrucoes"] else None
            gabarito = {"instrucoes": ref, "ms": round(estimado, 3) if estimado is not None else None,
                        "fonte": "estimado"}
        return {"sua": sua, "gabarito": gabarito}

    @staticmethod
    def _explain(res: dict, ordered: bool) -> dict:
        rows, expected = res.pop("linhas"), res.pop("esperado")
        n_rows, n_exp = [_normalize_row(r) for r in rows], [_normalize_row(r) for r in expected]
        cols = list(rows[0].keys()) if rows else []
        exp_cols = list(expected[0].keys()) if expected else []

        # casa cada linha sua com uma linha esperada (multiconjunto)
        remaining: dict = {}
        for i, r in enumerate(n_exp):
            remaining.setdefault(_row_sort_key(r), []).append(i)
        flags = []
        for r in n_rows:
            bucket = remaining.get(_row_sort_key(r))
            flags.append("ok" if bucket and bucket.pop(0) is not None else "sobra")
        missing = sorted(i for b in remaining.values() for i in b)

        dicas = []
        if res["status"] == "errado":
            mine, theirs = [c.lower() for c in cols], [c.lower() for c in exp_cols]
            if rows and mine != theirs and set(mine) != set(theirs):
                faltam = [c for c in exp_cols if c.lower() not in mine]
                sobram = [c for c in cols if c.lower() not in theirs]
                if faltam:
                    dicas.append("Faltam as colunas: " + ", ".join(faltam) + ".")
                if sobram:
                    dicas.append("Colunas que não deveriam estar aí: " + ", ".join(sobram) + ".")
            if len(rows) != len(expected):
                dicas.append(f"Sua query devolveu {len(rows)} linha(s); o esperado são {len(expected)}.")
            if ordered and not missing and all(f == "ok" for f in flags) and len(rows) == len(expected):
                dicas.append("As linhas estão todas certas, mas a ordem não. Confira o ORDER BY.")
            if not dicas:
                dicas.append("Algumas linhas não batem. Linhas em vermelho estão no seu resultado e não "
                             "no esperado; as riscadas estão no esperado e faltaram no seu.")
        return {
            "status": res["status"],
            "colunas": cols,
            "linhas": rows[:MAX_ROWS_SHOWN],
            "marcas": flags[:MAX_ROWS_SHOWN],
            "total_linhas": len(rows),
            "colunas_esperadas": exp_cols,
            "esperado": expected[:MAX_ROWS_SHOWN],
            "faltando": [i for i in missing if i < MAX_ROWS_SHOWN],
            "total_esperado": len(expected),
            "dicas": dicas,
        }

    def path(self, challenge_id: str, sql: str) -> dict:
        """Caminho dos dados: quantas linhas existem depois de cada etapa da query."""
        d = self._resolve(challenge_id)
        info = self._info(d)
        if not _strip_sql_comments(sql):
            return {"etapas": [], "erro": "Escreva uma query antes."}
        conn = self._fresh_db(info["dominio"])
        out = []
        try:
            for e in etapas(sql):
                item = {k: e.get(k) for k in ("tipo", "titulo", "trecho")}
                item["final"] = bool(e.get("final"))
                try:
                    cur = conn.execute(e["sql"])
                    rows = cur.fetchall()
                    item["colunas"] = [c[0] for c in cur.description or []]
                    item["linhas"] = len(rows)
                    item["amostra"] = [list(r) for r in rows[:AMOSTRA]]
                except sqlite3.Error as ex:
                    if "interrupted" in str(ex):
                        return {"etapas": out, "erro": "A query passou do tempo limite."}
                    if item["final"]:
                        return {"etapas": out, "erro": str(ex)}
                    continue  # etapa que não dá para isolar (ex.: alias usado no WHERE)
                out.append(item)
        finally:
            conn.close()
        return {"etapas": out}

    def save(self, challenge_id: str, sql: str) -> dict:
        d = self._resolve(challenge_id)
        info = self._info(d)
        if self._check(d, info, sql)["status"] != "certo":
            return {"salvo": False, "erro": "A query ainda não está certa — só respostas corretas vão para o answer.sql."}
        text = sql.strip() + "\n"
        (d / "answer.sql").write_text(text, encoding="utf-8", newline="\n")
        return {"salvo": True, **self._git(info)}

    @staticmethod
    def _mesma_query(a: str, b: str) -> bool:
        """Compara ignorando fim de linha (CRLF do Windows) e espaços nas pontas."""
        norm = lambda s: "\n".join(l.rstrip() for l in s.replace("\r\n", "\n").strip().split("\n"))  # noqa: E731
        return norm(a) == norm(b)

    @staticmethod
    def _git(info: dict) -> dict:
        rel = f"challenges/{info['modulo']}/{info['slug']}/answer.sql"
        branch = f"desafio-{info['modulo'].split('_', 1)[0]}-{info['slug'].replace('_', '-')}"
        return {
            "arquivo": rel,
            "git": [
                "git checkout main",
                "git pull",
                f"git checkout -b {branch}",
                f"git add {rel}",
                f'git commit -m "resolve desafio {info["modulo"]}/{info["numero"]} - {info["titulo"]}"',
                f"git push -u origin {branch}",
            ],
        }


# ------------------------------------------------------------------- HTTP
def make_handler(painel: Painel):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):  # silencioso no terminal
            pass

        def _send(self, code: int, body: bytes, ctype: str):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, code: int, data: dict):
            self._send(code, json.dumps(data, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

        def do_GET(self):
            url = urlparse(self.path)
            q = parse_qs(url.query)
            try:
                if url.path == "/" or url.path.endswith("/referencia-sql.md"):
                    # /docs/referencia-sql.md (link aberto em aba nova) também cai no painel,
                    # que abre a referência na seção do #
                    return self._send(200, HTML_FILE.read_bytes(), "text/html; charset=utf-8")
                if url.path.startswith("/vendor/"):
                    nome = url.path.rsplit("/", 1)[-1]
                    if url.path.count("/") != 2 or nome not in VENDOR:
                        return self._json(404, {"erro": "Arquivo não encontrado."})
                    return self._send(200, (VENDOR_DIR / nome).read_bytes(), VENDOR[nome])
                if url.path == "/webview":
                    return self._webview(q.get("url", [""])[0])
                if url.path == "/api/preferencias":
                    return self._json(200, painel.get_prefs())
                if url.path == "/api/referencia":
                    return self._json(200, painel.reference())
                if url.path == "/api/desafios":
                    return self._json(200, painel.list_challenges())
                if url.path == "/api/desafio":
                    return self._json(200, painel.get_challenge(q.get("id", [""])[0]))
                return self._json(404, {"erro": "Rota não encontrada."})
            except KeyError as e:
                return self._json(404, {"erro": str(e.args[0])})

        def _webview(self, alvo: str):
            host = self.headers.get("Host") or f"127.0.0.1:{self.server.server_address[1]}"
            if urlparse(f"http://{host}").hostname not in ("127.0.0.1", "localhost"):
                host = f"127.0.0.1:{self.server.server_address[1]}"
            nonce = secrets.token_urlsafe(16)
            try:
                corpo = webview.preparar(webview.buscar(alvo), alvo, f"http://{host}/webview?url=", nonce)
                codigo = 200
            except ValueError as e:
                corpo, codigo = webview.pagina_de_erro(str(e), alvo), 502
            dados = corpo.encode("utf-8")
            self.send_response(codigo)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(dados)))
            # o conteúdo é de terceiros: roda isolado (origem opaca, sem acesso ao painel) e
            # só o nosso script de aviso, com nonce, pode rodar — os da página foram removidos
            self.send_header("Content-Security-Policy",
                             "sandbox allow-scripts allow-popups allow-popups-to-escape-sandbox; "
                             f"script-src 'nonce-{nonce}'; object-src 'none'; frame-src 'none'")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(dados)

        def do_POST(self):
            # só aceita chamadas vindas do próprio painel
            origin = self.headers.get("Origin")
            if origin and urlparse(origin).hostname not in ("127.0.0.1", "localhost"):
                return self._json(403, {"erro": "Origem não permitida."})
            try:
                length = int(self.headers.get("Content-Length", 0))
                data = json.loads(self.rfile.read(min(length, 1_000_000)) or b"{}")
                if self.path == "/api/preferencias":
                    return self._json(200, painel.set_prefs(data))
                cid, sql = str(data.get("id", "")), str(data.get("sql", ""))
                if self.path == "/api/rodar":
                    return self._json(200, painel.run(cid, sql))
                if self.path == "/api/caminho":
                    return self._json(200, painel.path(cid, sql))
                if self.path == "/api/salvar":
                    return self._json(200, painel.save(cid, sql))
                return self._json(404, {"erro": "Rota não encontrada."})
            except KeyError as e:
                return self._json(404, {"erro": str(e.args[0])})
            except json.JSONDecodeError:
                return self._json(400, {"erro": "Requisição inválida."})
            except ValueError as e:
                return self._json(400, {"erro": str(e)})

    return Handler


class _Servidor(ThreadingHTTPServer):
    """Não deixa dois painéis dividirem a mesma porta.

    No Windows, `allow_reuse_address` (ligado por padrão no http.server) permite
    que um segundo processo escute na mesma porta sem erro — e as requisições
    podem cair no painel antigo, com código desatualizado.
    """

    allow_reuse_address = os.name != "nt"
    daemon_threads = True

    def server_bind(self):
        if os.name == "nt" and hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def main() -> None:
    parser = argparse.ArgumentParser(description="Painel no navegador para resolver os desafios.")
    parser.add_argument("--porta", type=int, default=8765)
    parser.add_argument("--sem-navegador", action="store_true", help="não abre o navegador sozinho")
    args = parser.parse_args()

    try:
        server = _Servidor(("127.0.0.1", args.porta), make_handler(Painel()))
    except OSError:
        print(f"A porta {args.porta} já está em uso — provavelmente um painel antigo ainda está aberto.\n"
              "Feche o outro terminal (Ctrl + C nele) e rode de novo, ou use outra porta:\n"
              f"  python scripts/painel.py --porta {args.porta + 1}")
        sys.exit(1)
    url = f"http://127.0.0.1:{args.porta}"
    print(f"Painel rodando em {url}  (Ctrl+C para parar)")
    if not args.sem_navegador:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPainel encerrado.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
