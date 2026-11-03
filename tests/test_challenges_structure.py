"""Garante que todo desafio em challenges/ segue o padrão do projeto."""
import json
import pathlib
import re

import pytest

ROOT = pathlib.Path(__file__).parent.parent
CHALLENGE_DIRS = sorted(p.parent for p in (ROOT / "challenges").glob("*/*/meta.json"))
REQUIRED_FILES = ["README.md", "meta.json", "answer.sql", "expected_output.json", "test_answer.py"]
POINTS_BY_DIFFICULTY = {"facil": 10, "medio": 20, "dificil": 30, "misto": 40}

# Módulos criados antes do padrão <NN>_<domínio>_<tema> — mantidos como estão.
LEGACY_MODULES = {"01_select_basico"}
MODULE_NAME = re.compile(r"^\d{2}_(?P<rest>[a-z0-9]+(?:_[a-z0-9]+)+)$")
CHALLENGE_NAME = re.compile(r"^\d{2}_[a-z0-9]+(?:_[a-z0-9]+)*$")


def _id(path: pathlib.Path) -> str:
    return f"{path.parent.name}/{path.name}"


@pytest.mark.parametrize("challenge_dir", CHALLENGE_DIRS, ids=_id)
def test_challenge_has_required_files(challenge_dir):
    missing = [name for name in REQUIRED_FILES if not (challenge_dir / name).is_file()]
    assert not missing, f"Arquivos faltando: {missing}"


@pytest.mark.parametrize("challenge_dir", CHALLENGE_DIRS, ids=_id)
def test_meta_is_consistent(challenge_dir):
    meta = json.loads((challenge_dir / "meta.json").read_text(encoding="utf-8"))

    assert (ROOT / "data" / meta["domain"] / "schema.sql").is_file()
    assert meta["points"] == POINTS_BY_DIFFICULTY[meta["difficulty"]]
    # O nome da pasta do módulo é "<NN>_<topic>".
    assert challenge_dir.parent.name.split("_", 1)[1] == meta["topic"]


@pytest.mark.parametrize("challenge_dir", CHALLENGE_DIRS, ids=_id)
def test_folder_names_follow_convention(challenge_dir):
    module = challenge_dir.parent.name
    meta = json.loads((challenge_dir / "meta.json").read_text(encoding="utf-8"))

    assert CHALLENGE_NAME.match(challenge_dir.name), (
        f"Pasta de desafio deve ser NN_nome_em_snake_case: {challenge_dir.name}"
    )
    if module in LEGACY_MODULES:
        return
    match = MODULE_NAME.match(module)
    assert match, f"Módulo deve ser NN_<dominio>_<tema>: {module}"
    # Um módulo = um domínio: todos os desafios usam o banco que o nome promete.
    assert match["rest"].startswith(meta["domain"] + "_"), (
        f"Módulo {module} contém desafio do domínio '{meta['domain']}'"
    )


@pytest.mark.parametrize("challenge_dir", CHALLENGE_DIRS, ids=_id)
def test_test_uses_fixture_of_challenge_domain(challenge_dir):
    meta = json.loads((challenge_dir / "meta.json").read_text(encoding="utf-8"))
    test_source = (challenge_dir / "test_answer.py").read_text(encoding="utf-8")

    assert f"def test_challenge({meta['domain']}_db)" in test_source


@pytest.mark.parametrize("challenge_dir", CHALLENGE_DIRS, ids=_id)
def test_expected_output_is_non_empty_list_of_rows(challenge_dir):
    expected = json.loads((challenge_dir / "expected_output.json").read_text(encoding="utf-8"))

    assert isinstance(expected, list) and expected, "expected_output.json vazio"
    columns = list(expected[0].keys())
    assert all(list(row.keys()) == columns for row in expected), "linhas com colunas diferentes"


@pytest.mark.parametrize("challenge_dir", CHALLENGE_DIRS, ids=_id)
def test_readme_tem_secao_para_consultar(challenge_dir):
    if challenge_dir.parent.name in LEGACY_MODULES:
        pytest.skip("módulo legado")
    readme = (challenge_dir / "README.md").read_text(encoding="utf-8")

    assert "\n## Para consultar\n" in readme, "Falta a seção '## Para consultar' no fim do README"
    assert "docs/referencia-sql.md#" in readme


@pytest.mark.parametrize("challenge_dir", [d for d in CHALLENGE_DIRS if d.parent.name not in LEGACY_MODULES],
                         ids=lambda d: f"{d.parent.name}/{d.name}")
def test_para_consultar_so_aponta_para_a_referencia(challenge_dir):
    readme = (challenge_dir / "README.md").read_text(encoding="utf-8")
    secao = readme.split("\n## Para consultar\n", 1)[1]
    externos = [l for l in secao.splitlines() if l.startswith("- ") and "](http" in l]
    assert not externos, "Links externos ficam só na referência (linha 'Documentação:'): " + externos[0]
