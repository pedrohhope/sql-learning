"""Desempenho de uma query: tempo e "trabalho" do SQLite. Só informativo, nunca critério.

Duas medidas:

* **instruções** — quantas instruções da máquina virtual do SQLite a query executou
  (contadas com ``set_progress_handler(..., 1)``). Não depende do computador, então
  dá para comparar com o gabarito mesmo sem ele estar na máquina.
* **tempo** — mediana de algumas execuções, em ms. Depende do computador.

As instruções dos gabaritos ficam em ``data/desempenho_gabarito.json``, gerado por::

    python scripts/desempenho.py          # precisa da pasta solutions/ (só o mentor tem)

Rode de novo ao criar desafios ou mudar os dados; ``tests/test_desempenho.py`` acusa
quando o arquivo está desatualizado.
"""
from __future__ import annotations

import json
import pathlib
import sqlite3
import statistics
import sys
import time
from typing import Callable

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from support.runner import run_query  # noqa: E402

ARQUIVO = ROOT / "data" / "desempenho_gabarito.json"
REPETICOES = 5
ORCAMENTO_S = 0.5      # tempo máximo gasto medindo cada query
PRAZO_S = 5.0          # mesma ideia do limite do painel: CTE sem fim não trava nada


def contar_instrucoes(conn: sqlite3.Connection, sql: str, prazo_s: float = PRAZO_S) -> int:
    n = 0
    limite = time.monotonic() + prazo_s

    def passo() -> int:
        nonlocal n
        n += 1
        return 1 if n % 10_000 == 0 and time.monotonic() > limite else 0

    conn.set_progress_handler(passo, 1)
    try:
        run_query(conn, sql)
    finally:
        conn.set_progress_handler(None, 0)
    return n


def medir(abrir: Callable[[], sqlite3.Connection], sql: str,
          repeticoes: int = REPETICOES, orcamento_s: float = ORCAMENTO_S) -> dict:
    """Instruções (uma execução contada) + mediana do tempo das execuções seguintes."""
    conn = abrir()
    try:
        instrucoes = contar_instrucoes(conn, sql)        # também serve de aquecimento
        tempos, fim = [], time.perf_counter() + orcamento_s
        while len(tempos) < repeticoes and (not tempos or time.perf_counter() < fim):
            t = time.perf_counter()
            run_query(conn, sql)
            tempos.append((time.perf_counter() - t) * 1000)
    finally:
        conn.close()
    return {"instrucoes": instrucoes, "ms": round(statistics.median(tempos), 3), "execucoes": len(tempos)}


def carregar() -> dict:
    try:
        return json.loads(ARQUIVO.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


def gerar(root: pathlib.Path = ROOT) -> dict:
    from scripts.painel import Painel   # import tardio: painel importa este módulo

    painel = Painel(root)
    saida = {}
    for f in sorted((root / "solutions").glob("*/*.sql")):
        cid = f"{f.parent.name}/{f.stem}"
        info = painel._info(painel._resolve(cid))
        conn = painel._fresh_db(info["dominio"])
        try:
            saida[cid] = contar_instrucoes(conn, f.read_text(encoding="utf-8"))
        finally:
            conn.close()
    return saida


def main() -> None:
    if not (ROOT / "solutions").is_dir():
        sys.exit("Pasta solutions/ não encontrada: só dá para gerar a referência na máquina do mentor.")
    dados = gerar()
    ARQUIVO.write_text(json.dumps(dados, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(dados)} gabaritos medidos -> {ARQUIVO.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
