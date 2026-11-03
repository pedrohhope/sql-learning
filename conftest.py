import pathlib
import sqlite3

import pytest

ROOT = pathlib.Path(__file__).parent
DATA_DIR = ROOT / "data"


def _build_db(domain: str) -> sqlite3.Connection:
    domain_dir = DATA_DIR / domain
    schema_sql = (domain_dir / "schema.sql").read_text(encoding="utf-8")
    seed_sql = (domain_dir / "seed.sql").read_text(encoding="utf-8")
    conn = sqlite3.connect(":memory:")
    conn.executescript(schema_sql)
    conn.executescript(seed_sql)
    return conn


@pytest.fixture
def loja_db():
    conn = _build_db("loja")
    yield conn
    conn.close()


@pytest.fixture
def escola_db():
    conn = _build_db("escola")
    yield conn
    conn.close()


@pytest.fixture
def streaming_db():
    conn = _build_db("streaming")
    yield conn
    conn.close()


@pytest.fixture
def eventos_db():
    conn = _build_db("eventos")
    yield conn
    conn.close()


@pytest.fixture
def logistica_db():
    conn = _build_db("logistica")
    yield conn
    conn.close()


@pytest.fixture
def varejo_db():
    conn = _build_db("varejo")
    yield conn
    conn.close()


@pytest.fixture
def saas_db():
    conn = _build_db("saas")
    yield conn
    conn.close()
