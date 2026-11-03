"""Comparação de desempenho do painel (só informativa)."""
import json
import shutil
import sqlite3

import pytest

from scripts import desempenho
from scripts.painel import ROOT, Painel

LEGADO = {"01_select_basico"}
ID = "02_loja_joins_group_by/01_faturamento_por_categoria"
GABARITO = (ROOT / "solutions" / "02_loja_joins_group_by" / "01_faturamento_por_categoria.sql")


def _db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE t (x INTEGER)")
    conn.executemany("INSERT INTO t VALUES (?)", [(i,) for i in range(200)])
    return conn


def test_instrucoes_sao_deterministicas_e_crescem_com_o_trabalho():
    leve = desempenho.contar_instrucoes(_db(), "SELECT COUNT(*) FROM t")
    assert leve == desempenho.contar_instrucoes(_db(), "SELECT COUNT(*) FROM t")
    pesada = desempenho.contar_instrucoes(_db(), "SELECT COUNT(*) FROM t a, t b")
    assert pesada > 50 * leve


def test_medir_devolve_mediana():
    m = desempenho.medir(_db, "SELECT SUM(x) FROM t", repeticoes=3)
    assert m["instrucoes"] > 0 and m["ms"] >= 0 and 1 <= m["execucoes"] <= 3


def test_todo_desafio_novo_tem_referencia():
    ref = desempenho.carregar()
    ids = {f"{p.parent.parent.name}/{p.parent.name}" for p in (ROOT / "challenges").glob("*/*/meta.json")}
    faltando = sorted(i for i in ids if i.split("/")[0] not in LEGADO and i not in ref)
    assert not faltando, "Rode python scripts/desempenho.py: " + ", ".join(faltando)


@pytest.mark.skipif(not (ROOT / "solutions").is_dir(), reason="pasta solutions/ ausente (só existe para o mentor)")
def test_referencia_esta_atualizada():
    assert desempenho.gerar() == desempenho.carregar(), "Rode python scripts/desempenho.py"


@pytest.fixture
def sem_gabarito(tmp_path):
    """Cópia do repositório sem solutions/, como o aluno tem."""
    for nome in ("challenges", "data", "support", "scripts"):
        shutil.copytree(ROOT / nome, tmp_path / nome, ignore=shutil.ignore_patterns("__pycache__"))
    return Painel(tmp_path)


def test_sem_gabarito_usa_referencia_e_estima_tempo(sem_gabarito, monkeypatch):
    monkeypatch.setattr(desempenho, "ARQUIVO", sem_gabarito.root / "data" / "desempenho_gabarito.json")
    sql = "SELECT 1 AS x"
    d = sem_gabarito.run(ID, sql)["desempenho"]
    ref = desempenho.carregar()[ID]
    assert d["gabarito"]["fonte"] == "estimado" and d["gabarito"]["instrucoes"] == ref
    assert d["gabarito"]["ms"] == pytest.approx(d["sua"]["ms"] * ref / d["sua"]["instrucoes"], abs=1e-3)


@pytest.mark.skipif(not GABARITO.is_file(), reason="pasta solutions/ ausente (só existe para o mentor)")
def test_com_gabarito_mede_os_dois():
    sql = GABARITO.read_text(encoding="utf-8")
    r = Painel(ROOT).run(ID, sql)
    assert r["status"] == "certo"
    d = r["desempenho"]
    assert d["gabarito"]["fonte"] == "medido"
    assert d["sua"]["instrucoes"] == d["gabarito"]["instrucoes"]   # mesma query, mesmo trabalho


def test_legado_sem_referencia():
    ids = sorted(p.parent for p in (ROOT / "challenges" / "01_select_basico").glob("*/meta.json"))
    cid = f"01_select_basico/{ids[0].name}"
    d = Painel(ROOT).run(cid, "SELECT * FROM customers")["desempenho"]
    assert d["sua"]["instrucoes"] > 0 and d["gabarito"] is None


def test_desempenho_nao_muda_o_veredito():
    r = Painel(ROOT).run(ID, "SELECT 1 AS x")
    assert r["status"] == "errado" and "desempenho" in r
