import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent.parent


def test_generate_expected_creates_json_from_query(tmp_path):
    sql_file = tmp_path / "solucao.sql"
    sql_file.write_text("SELECT name FROM categories ORDER BY id", encoding="utf-8")
    out_file = tmp_path / "expected_output.json"

    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "generate_expected.py"),
            str(sql_file),
            "--domain",
            "loja",
            "--out",
            str(out_file),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )

    assert result.returncode == 0, result.stderr
    data = json.loads(out_file.read_text(encoding="utf-8"))
    assert data == [
        {"name": "Eletrônicos"},
        {"name": "Livros"},
        {"name": "Casa"},
        {"name": "Esportes"},
        {"name": "Brinquedos"},
        {"name": "Roupas"},
    ]
