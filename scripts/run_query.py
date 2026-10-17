"""Roda a answer.sql de um desafio contra o banco e mostra o resultado em tabela."""
import json
import pathlib
import sqlite3
import sys

ROOT = pathlib.Path(__file__).parent.parent
CHALLENGES_DIR = ROOT / "challenges"
DATA_DIR = ROOT / "data"


def build_db(domain: str) -> sqlite3.Connection:
    domain_dir = DATA_DIR / domain
    conn = sqlite3.connect(":memory:")
    conn.executescript((domain_dir / "schema.sql").read_text(encoding="utf-8"))
    conn.executescript((domain_dir / "seed.sql").read_text(encoding="utf-8"))
    return conn


def print_table(cursor: sqlite3.Cursor) -> None:
    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()
    widths = [
        max(len(columns[i]), *(len(str(row[i])) for row in rows)) if rows else len(columns[i])
        for i in range(len(columns))
    ]

    def render(values: tuple) -> str:
        return "  ".join(str(value).ljust(width) for value, width in zip(values, widths))

    print(render(columns))
    print("  ".join("-" * width for width in widths))
    for row in rows:
        print(render(row))
    print(f"\n({len(rows)} linha{'s' if len(rows) != 1 else ''})")


def main() -> None:
    if len(sys.argv) != 2:
        print("Uso: python scripts/run_query.py <pasta-do-desafio>")
        print("Exemplo: python scripts/run_query.py challenges/01_select_basico/01_select_tudo")
        sys.exit(1)

    challenge_dir = pathlib.Path(sys.argv[1])
    if not challenge_dir.is_absolute():
        challenge_dir = ROOT / challenge_dir

    meta = json.loads((challenge_dir / "meta.json").read_text(encoding="utf-8"))
    query = (challenge_dir / "answer.sql").read_text(encoding="utf-8")

    conn = build_db(meta["domain"])
    try:
        cursor = conn.execute(query)
        print_table(cursor)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
