"""Gera expected_output.json a partir de uma query-solução.

Ferramenta de mentor: monta o banco do domínio em memória (schema.sql +
seed.sql de data/<domain>/), roda a query-solução e grava o resultado como
uma lista de objetos JSON em UTF-8 (acentos literais, sem escapes \\uXXXX).

Uso:
    python scripts/generate_expected.py solutions/01_select_tudo.sql \\
        --domain loja --out challenges/01_select_basico/01_select_tudo/expected_output.json
"""

import argparse
import json
import pathlib
import sqlite3
import sys

ROOT = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

from support.runner import run_query  # noqa: E402


def build_connection(domain: str) -> sqlite3.Connection:
    """Cria um banco SQLite em memória com o schema e o seed de ``domain``."""
    domain_dir = ROOT / "data" / domain
    if not domain_dir.is_dir():
        available = sorted(p.name for p in (ROOT / "data").glob("*") if p.is_dir())
        raise SystemExit(
            f"Domínio '{domain}' não encontrado em {ROOT / 'data'}. "
            f"Domínios disponíveis: {', '.join(available) or 'nenhum'}."
        )
    schema_sql = (domain_dir / "schema.sql").read_text(encoding="utf-8")
    seed_sql = (domain_dir / "seed.sql").read_text(encoding="utf-8")
    conn = sqlite3.connect(":memory:")
    conn.executescript(schema_sql)
    conn.executescript(seed_sql)
    return conn


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "sql_file",
        type=pathlib.Path,
        help="arquivo .sql com a query-solução",
    )
    parser.add_argument(
        "--domain",
        required=True,
        help="nome da pasta em data/ com schema.sql e seed.sql (ex.: loja)",
    )
    parser.add_argument(
        "--out",
        required=True,
        type=pathlib.Path,
        help="caminho do expected_output.json a escrever",
    )
    args = parser.parse_args()

    if not args.sql_file.is_file():
        raise SystemExit(f"Arquivo de query não encontrado: {args.sql_file}")

    conn = build_connection(args.domain)
    try:
        sql_text = args.sql_file.read_text(encoding="utf-8")
        result = run_query(conn, sql_text)
    finally:
        conn.close()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"Gerado {args.out} com {len(result)} linha(s).")


if __name__ == "__main__":
    main()
