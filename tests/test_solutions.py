"""Confere os gabaritos do mentor contra os expected_output.json.

Só roda onde existe a pasta ``solutions/`` (git-ignored), ou seja, na máquina
do mentor. No CI e na máquina do aluno os testes são pulados.

Convenção: ``solutions/<modulo>/<desafio>.sql`` é o gabarito de
``challenges/<modulo>/<desafio>/``.
"""
import json
import pathlib
import sqlite3

import pytest

from support.runner import assert_same_result, run_query

ROOT = pathlib.Path(__file__).parent.parent
SOLUTIONS_DIR = ROOT / "solutions"
SOLUTION_FILES = sorted(SOLUTIONS_DIR.glob("*/*.sql")) if SOLUTIONS_DIR.is_dir() else []


def _build_db(domain: str) -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    for name in ("schema.sql", "seed.sql"):
        conn.executescript((ROOT / "data" / domain / name).read_text(encoding="utf-8"))
    return conn


@pytest.mark.skipif(not SOLUTION_FILES, reason="pasta solutions/ ausente (só existe para o mentor)")
@pytest.mark.parametrize(
    "solution_file", SOLUTION_FILES, ids=lambda p: f"{p.parent.name}/{p.stem}"
)
def test_solution_matches_expected_output(solution_file):
    challenge_dir = ROOT / "challenges" / solution_file.parent.name / solution_file.stem
    assert challenge_dir.is_dir(), f"Gabarito sem desafio correspondente: {challenge_dir}"

    meta = json.loads((challenge_dir / "meta.json").read_text(encoding="utf-8"))
    expected = json.loads((challenge_dir / "expected_output.json").read_text(encoding="utf-8"))
    ordered = "ordered=True" in (challenge_dir / "test_answer.py").read_text(encoding="utf-8")

    conn = _build_db(meta["domain"])
    try:
        result = run_query(conn, solution_file.read_text(encoding="utf-8"))
    finally:
        conn.close()

    assert_same_result(result, expected, ordered=ordered)
