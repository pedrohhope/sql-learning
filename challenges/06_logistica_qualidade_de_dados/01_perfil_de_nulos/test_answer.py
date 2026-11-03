import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(logistica_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(logistica_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
