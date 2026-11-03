"""A referência (docs/referencia-sql.md) precisa estar sempre correta:
todo exemplo roda no banco loja e todo link interno aponta para uma seção que existe.
"""
import pathlib
import re
import sqlite3

import pytest

ROOT = pathlib.Path(__file__).parent.parent
REFERENCIA = ROOT / "docs" / "referencia-sql.md"
TEXTO = REFERENCIA.read_text(encoding="utf-8")
EXEMPLOS = re.findall(r"```sql\n(.*?)```", TEXTO, flags=re.S)


def ancora(titulo: str) -> str:
    """Mesmo algoritmo do GitHub (e do painel) para o id de um título."""
    return re.sub(r"[^\w\- ]", "", titulo.strip().lower()).replace(" ", "-")


def ancoras_do_documento() -> set[str]:
    return {ancora(t) for t in re.findall(r"^#{2,3}\s+(.+)$", TEXTO, flags=re.M)}


def test_ha_exemplos():
    assert len(EXEMPLOS) >= 20


@pytest.mark.parametrize("sql", EXEMPLOS, ids=lambda s: s.strip().splitlines()[0][:40])
def test_exemplo_roda_no_banco_loja(loja_db, sql):
    comandos = [c for c in sql.split(";") if c.strip()]
    assert comandos
    for comando in comandos:
        loja_db.execute(comando).fetchall()  # comentário solto no fim também é aceito


def test_links_internos_apontam_para_secoes_existentes():
    links = re.findall(r"\]\(#([^)]+)\)", TEXTO)
    faltando = sorted(set(links) - ancoras_do_documento())
    assert not faltando, f"Âncoras inexistentes: {faltando}"


def test_links_dos_enunciados_apontam_para_secoes_existentes():
    ancoras = ancoras_do_documento()
    problemas = []
    for readme in sorted((ROOT / "challenges").glob("*/*/README.md")):
        for alvo in re.findall(r"referencia-sql\.md#([^)\s]+)\)", readme.read_text(encoding="utf-8")):
            if alvo not in ancoras:
                problemas.append(f"{readme.parent.parent.name}/{readme.parent.name}: #{alvo}")
    assert not problemas, "\n".join(problemas)
