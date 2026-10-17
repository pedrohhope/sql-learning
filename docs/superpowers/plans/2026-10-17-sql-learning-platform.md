# SQL Learning Platform (Infra + Lote 1) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the SQL-challenge grading engine (SQLite fixtures, result comparator, expected-output generator, progress/gamification script, CI) and ship the first fully working, testable batch of 10 "SELECT básico" challenges on the `loja` domain.

**Architecture:** A generic pytest-based engine (`conftest.py`, `support/runner.py`) loads a SQLite database from `data/<domain>/{schema,seed}.sql` fresh for every test, runs the student's `answer.sql`, and compares the resulting rows (as data, not SQL text) against a pre-generated `expected_output.json`. Each challenge is a self-contained folder with the same 4 files; `scripts/generate_expected.py` produces the golden output from a mentor-only solution query so no one hand-types expected JSON. `scripts/progresso.py` recomputes points/level/progress on demand by running the challenge tests — no persisted state. GitHub Actions runs the whole suite on every PR.

**Tech Stack:** Python 3, pytest, sqlite3 (stdlib), GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-10-17-sql-learning-platform-design.md`

## Global Constraints

- Única dependência de teste é `pytest` (stdlib `sqlite3` para o banco) — sem servidor de banco externo (spec §2, §3).
- Todo banco é SQLite **em memória**, montado do zero a cada execução de teste — nunca persistido em disco (spec §5).
- `expected_output.json` é **sempre** gerado por `scripts/generate_expected.py` a partir de uma query real em `solutions/`, nunca digitado manualmente (spec §6).
- A pasta `solutions/` nunca é commitada — está no `.gitignore` (spec §2, §6).
- A comparação de resultado é por **dados** (linhas/colunas), nunca por texto de SQL (spec §2, §5).
- `scripts/progresso.py` não mantém estado persistente; recalcula tudo a cada execução rodando os testes dos desafios (spec §7).
- Todo arquivo lido/escrito usa encoding UTF-8 explícito — o seed de dados tem texto em PT-BR com acentos (ex: "São Paulo", "Eletrônicos").

## Review Focus

- **Texto acentuado (UTF-8):** nomes como "São Paulo" e "Eletrônicos" devem sobreviver ao round-trip arquivo → banco → JSON → arquivo sem virar `?`/mojibake. Testado na Task 4.
- **SQL inválido/vazio em `answer.sql`:** deve falhar com um erro legível (não um traceback incompreensível para um iniciante). Testado na Task 3.
- **Tipos numéricos equivalentes (INTEGER vs REAL):** `10` e `10.0` devem ser considerados iguais na comparação, já que SQLite pode retornar qualquer um dos dois para colunas `REAL`. Testado na Task 3.
- **Valores `NULL`:** devem ir e voltar corretamente entre `None` (Python) e `null` (JSON) na comparação. Testado na Task 3.
- **Nome de coluna com case diferente:** `SELECT Price` do aluno deve bater com `price` esperado (comparação case-insensitive nas chaves). Testado na Task 3.

---

## Task 1: Scaffolding do projeto

**Files:**
- Create: `requirements.txt`
- Create: `.gitignore`
- Create: `support/__init__.py`
- Create: `scripts/__init__.py`
- Create: `tests/__init__.py` (vazio — apenas para manter o pacote consistente; não é estritamente necessário para o pytest, mas documenta a intenção)

**Interfaces:**
- Produces: diretórios `data/`, `challenges/`, `scripts/`, `support/`, `tests/`, `docs/` existentes e prontos para as próximas tasks.

- [ ] **Step 1: Criar a estrutura de diretórios**

```bash
mkdir -p data challenges scripts support tests docs
```

- [ ] **Step 2: Criar `requirements.txt`**

```
pytest>=8.0,<9.0
```

- [ ] **Step 3: Criar `.gitignore`**

```
solutions/
__pycache__/
*.pyc
.pytest_cache/
.venv/
venv/
```

- [ ] **Step 4: Criar os `__init__.py` vazios**

```bash
touch support/__init__.py scripts/__init__.py tests/__init__.py
```

- [ ] **Step 5: Instalar dependências e verificar que o pytest roda sem erro**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest --collect-only
```

Expected: `collected 0 items` (ainda não existe nenhum teste), sem erros de import/config.

- [ ] **Step 6: Commit**

```bash
git add requirements.txt .gitignore support/__init__.py scripts/__init__.py tests/__init__.py
git commit -m "chore: scaffold project structure"
```

---

## Task 2: Domínio `loja` (schema + seed) e fixture `loja_db`

**Files:**
- Create: `data/loja/schema.sql`
- Create: `data/loja/seed.sql`
- Create: `conftest.py`
- Test: `tests/test_fixtures.py`

**Interfaces:**
- Produces: fixture pytest `loja_db` (injetável em qualquer teste, tipo `sqlite3.Connection`, fechada automaticamente ao fim do teste). Linhas: `categories=6`, `products=20`, `customers=15`, `orders=20`, `order_items=25`.

- [ ] **Step 1: Escrever o teste que falha (fixture ainda não existe)**

`tests/test_fixtures.py`:
```python
def test_loja_db_has_expected_row_counts(loja_db):
    counts = {}
    for table in ["categories", "products", "customers", "orders", "order_items"]:
        cursor = loja_db.execute(f"SELECT COUNT(*) FROM {table}")
        counts[table] = cursor.fetchone()[0]

    assert counts == {
        "categories": 6,
        "products": 20,
        "customers": 15,
        "orders": 20,
        "order_items": 25,
    }
```

- [ ] **Step 2: Rodar e confirmar que falha**

Run: `pytest tests/test_fixtures.py -v`
Expected: ERROR — `fixture 'loja_db' not found`

- [ ] **Step 3: Criar `data/loja/schema.sql`**

```sql
CREATE TABLE categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category_id INTEGER NOT NULL REFERENCES categories(id),
    price REAL NOT NULL,
    stock INTEGER NOT NULL
);

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    city TEXT NOT NULL,
    signup_date TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    order_date TEXT NOT NULL,
    status TEXT NOT NULL
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL REFERENCES orders(id),
    product_id INTEGER NOT NULL REFERENCES products(id),
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL
);
```

- [ ] **Step 4: Criar `data/loja/seed.sql`**

```sql
INSERT INTO categories (id, name) VALUES
    (1, 'Eletrônicos'),
    (2, 'Livros'),
    (3, 'Casa'),
    (4, 'Esportes'),
    (5, 'Brinquedos'),
    (6, 'Roupas');

INSERT INTO products (id, name, category_id, price, stock) VALUES
    (1, 'Fone Bluetooth', 1, 150.00, 40),
    (2, 'Smartphone X10', 1, 2200.00, 15),
    (3, 'Notebook Pro', 1, 4800.00, 8),
    (4, 'Carregador USB-C', 1, 60.00, 100),
    (5, 'Livro SQL Essencial', 2, 89.90, 30),
    (6, 'Livro Clean Code', 2, 120.00, 25),
    (7, 'Livro Python Fluente', 2, 110.00, 20),
    (8, 'Gibi Aventuras', 2, 15.00, 60),
    (9, 'Panela Antiaderente', 3, 95.00, 35),
    (10, 'Jogo de Toalhas', 3, 70.00, 45),
    (11, 'Aspirador Robô', 3, 1200.00, 10),
    (12, 'Luminária LED', 3, 80.00, 50),
    (13, 'Bola de Futebol', 4, 55.00, 70),
    (14, 'Tênis de Corrida', 4, 320.00, 40),
    (15, 'Bicicleta Aro 29', 4, 2100.00, 12),
    (16, 'Carrinho Controle Remoto', 5, 180.00, 25),
    (17, 'Quebra-cabeça 1000 peças', 5, 45.00, 60),
    (18, 'Camiseta Básica', 6, 39.90, 100),
    (19, 'Jaqueta Jeans', 6, 199.90, 30),
    (20, 'Boné Esportivo', 6, 49.90, 80);

INSERT INTO customers (id, name, email, city, signup_date) VALUES
    (1, 'Ana Silva', 'ana.silva@email.com', 'São Paulo', '2023-01-10'),
    (2, 'Bruno Costa', 'bruno.costa@email.com', 'Rio de Janeiro', '2023-02-15'),
    (3, 'Carla Souza', 'carla.souza@email.com', 'Belo Horizonte', '2023-03-02'),
    (4, 'Diego Lima', 'diego.lima@email.com', 'São Paulo', '2023-03-20'),
    (5, 'Elisa Martins', 'elisa.martins@email.com', 'Curitiba', '2023-04-05'),
    (6, 'Fabio Rocha', 'fabio.rocha@email.com', 'Porto Alegre', '2023-04-18'),
    (7, 'Giovana Alves', 'giovana.alves@email.com', 'São Paulo', '2023-05-01'),
    (8, 'Hugo Pereira', 'hugo.pereira@email.com', 'Salvador', '2023-05-22'),
    (9, 'Isabela Gomes', 'isabela.gomes@email.com', 'Recife', '2023-06-10'),
    (10, 'João Ferreira', 'joao.ferreira@email.com', 'São Paulo', '2023-06-25'),
    (11, 'Karina Dias', 'karina.dias@email.com', 'Rio de Janeiro', '2023-07-08'),
    (12, 'Lucas Nunes', 'lucas.nunes@email.com', 'Fortaleza', '2023-07-30'),
    (13, 'Mariana Teixeira', 'mariana.teixeira@email.com', 'Belo Horizonte', '2023-08-14'),
    (14, 'Nelson Barros', 'nelson.barros@email.com', 'Curitiba', '2023-09-01'),
    (15, 'Olivia Cardoso', 'olivia.cardoso@email.com', 'São Paulo', '2023-09-19');

INSERT INTO orders (id, customer_id, order_date, status) VALUES
    (1, 1, '2023-10-01', 'pago'),
    (2, 2, '2023-10-02', 'pago'),
    (3, 1, '2023-10-05', 'pendente'),
    (4, 3, '2023-10-06', 'pago'),
    (5, 4, '2023-10-07', 'cancelado'),
    (6, 5, '2023-10-08', 'pago'),
    (7, 2, '2023-10-10', 'pago'),
    (8, 6, '2023-10-11', 'pendente'),
    (9, 7, '2023-10-12', 'pago'),
    (10, 8, '2023-10-13', 'pago'),
    (11, 3, '2023-10-15', 'pago'),
    (12, 9, '2023-10-16', 'cancelado'),
    (13, 10, '2023-10-18', 'pago'),
    (14, 1, '2023-10-20', 'pago'),
    (15, 11, '2023-10-21', 'pendente'),
    (16, 12, '2023-10-22', 'pago'),
    (17, 13, '2023-10-23', 'pago'),
    (18, 14, '2023-10-25', 'pago'),
    (19, 15, '2023-10-27', 'pendente'),
    (20, 2, '2023-10-28', 'pago');

INSERT INTO order_items (id, order_id, product_id, quantity, unit_price) VALUES
    (1, 1, 2, 1, 2200.00),
    (2, 1, 4, 2, 60.00),
    (3, 2, 5, 1, 89.90),
    (4, 3, 1, 1, 150.00),
    (5, 4, 9, 2, 95.00),
    (6, 4, 12, 1, 80.00),
    (7, 5, 14, 1, 320.00),
    (8, 6, 6, 1, 120.00),
    (9, 6, 8, 3, 15.00),
    (10, 7, 3, 1, 4800.00),
    (11, 8, 16, 1, 180.00),
    (12, 9, 18, 4, 39.90),
    (13, 10, 20, 2, 49.90),
    (14, 11, 2, 1, 2200.00),
    (15, 12, 17, 1, 45.00),
    (16, 13, 19, 1, 199.90),
    (17, 14, 1, 3, 150.00),
    (18, 14, 4, 1, 60.00),
    (19, 15, 13, 2, 55.00),
    (20, 16, 10, 1, 70.00),
    (21, 17, 15, 1, 2100.00),
    (22, 18, 7, 1, 110.00),
    (23, 19, 11, 1, 1200.00),
    (24, 20, 5, 2, 89.90),
    (25, 20, 6, 1, 120.00);
```

- [ ] **Step 5: Criar `conftest.py`**

```python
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
```

- [ ] **Step 6: Rodar o teste e confirmar que passa**

Run: `pytest tests/test_fixtures.py -v`
Expected: PASS

- [ ] **Step 7: Commit**

```bash
git add data/loja/schema.sql data/loja/seed.sql conftest.py tests/test_fixtures.py
git commit -m "feat: add loja domain schema, seed data and loja_db fixture"
```

---

## Task 3: `support/runner.py` — execução e comparação de queries

**Files:**
- Create: `support/runner.py`
- Test: `tests/test_runner.py`

**Interfaces:**
- Consumes: nada de tasks anteriores (módulo independente, só usa `sqlite3` da stdlib).
- Produces:
  - `run_query(conn: sqlite3.Connection, sql_text: str) -> list[dict]`
  - `assert_same_result(actual: list[dict], expected: list[dict], ordered: bool = False) -> None` (levanta `AssertionError` em caso de divergência)

- [ ] **Step 1: Escrever os testes que falham**

`tests/test_runner.py`:
```python
import sqlite3

import pytest

from support.runner import assert_same_result, run_query


def test_run_query_returns_list_of_dicts():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE t (a INTEGER, b TEXT)")
    conn.execute("INSERT INTO t VALUES (1, 'x'), (2, 'y')")

    result = run_query(conn, "SELECT a, b FROM t ORDER BY a")

    assert result == [{"a": 1, "b": "x"}, {"a": 2, "b": "y"}]


def test_run_query_raises_clear_error_for_invalid_sql():
    conn = sqlite3.connect(":memory:")

    with pytest.raises(sqlite3.OperationalError):
        run_query(conn, "-- escreva sua query aqui")


def test_assert_same_result_passes_when_rows_match_unordered():
    actual = [{"a": 2}, {"a": 1}]
    expected = [{"a": 1}, {"a": 2}]

    assert_same_result(actual, expected, ordered=False)  # não deve levantar


def test_assert_same_result_fails_when_rows_differ():
    actual = [{"a": 1}]
    expected = [{"a": 1}, {"a": 2}]

    with pytest.raises(AssertionError):
        assert_same_result(actual, expected, ordered=False)


def test_assert_same_result_respects_order_when_ordered_true():
    actual = [{"a": 2}, {"a": 1}]
    expected = [{"a": 1}, {"a": 2}]

    with pytest.raises(AssertionError):
        assert_same_result(actual, expected, ordered=True)


def test_assert_same_result_is_case_insensitive_on_column_names():
    actual = [{"Nome": "Ana"}]
    expected = [{"nome": "Ana"}]

    assert_same_result(actual, expected, ordered=False)  # não deve levantar


def test_assert_same_result_treats_int_and_float_as_equal():
    actual = [{"total": 10}]
    expected = [{"total": 10.0}]

    assert_same_result(actual, expected, ordered=False)  # não deve levantar


def test_assert_same_result_handles_null_values():
    actual = [{"apelido": None}]
    expected = [{"apelido": None}]

    assert_same_result(actual, expected, ordered=False)  # não deve levantar
```

- [ ] **Step 2: Rodar e confirmar que falham**

Run: `pytest tests/test_runner.py -v`
Expected: FAIL/ERROR em todos — `ModuleNotFoundError: No module named 'support.runner'`

- [ ] **Step 3: Implementar `support/runner.py`**

```python
import sqlite3


def run_query(conn: sqlite3.Connection, sql_text: str) -> list[dict]:
    conn.row_factory = sqlite3.Row
    cursor = conn.execute(sql_text)
    rows = cursor.fetchall()
    return [dict(row) for row in rows]


def _normalize_row(row: dict) -> dict:
    return {str(key).lower(): value for key, value in row.items()}


def assert_same_result(
    actual: list[dict], expected: list[dict], ordered: bool = False
) -> None:
    norm_actual = [_normalize_row(row) for row in actual]
    norm_expected = [_normalize_row(row) for row in expected]

    if ordered:
        matches = norm_actual == norm_expected
    else:
        matches = sorted(norm_actual, key=repr) == sorted(norm_expected, key=repr)

    if not matches:
        raise AssertionError(_diff_message(norm_actual, norm_expected))


def _diff_message(actual: list[dict], expected: list[dict]) -> str:
    lines = ["Resultado da sua query não bate com o esperado.", "", "Esperado:"]
    lines.extend(f"  {row}" for row in expected)
    lines.append("")
    lines.append("Obtido:")
    lines.extend(f"  {row}" for row in actual)
    return "\n".join(lines)
```

- [ ] **Step 4: Rodar e confirmar que passam**

Run: `pytest tests/test_runner.py -v`
Expected: PASS (8 testes)

- [ ] **Step 5: Commit**

```bash
git add support/runner.py tests/test_runner.py
git commit -m "feat: add query runner and result comparator"
```

---

## Task 4: `scripts/generate_expected.py` — gera o gabarito de dados

**Files:**
- Create: `scripts/generate_expected.py`
- Test: `tests/test_generate_expected.py`

**Interfaces:**
- Consumes: `data/<domain>/{schema,seed}.sql` (Task 2), `support.runner.run_query` (Task 3).
- Produces: CLI `python scripts/generate_expected.py <sql_file> --domain <domain> --out <path>` que escreve um JSON (lista de objetos, UTF-8, `ensure_ascii=False`) com o resultado da query em `<path>`.

- [ ] **Step 1: Escrever o teste que falha**

`tests/test_generate_expected.py`:
```python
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
```

- [ ] **Step 2: Rodar e confirmar que falha**

Run: `pytest tests/test_generate_expected.py -v`
Expected: FAIL — `returncode != 0` ou `FileNotFoundError` (script ainda não existe)

- [ ] **Step 3: Implementar `scripts/generate_expected.py`**

```python
"""Gera expected_output.json a partir de uma query-solução.

Uso:
    python scripts/generate_expected.py solutions/01_select_tudo.sql \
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
    domain_dir = ROOT / "data" / domain
    schema_sql = (domain_dir / "schema.sql").read_text(encoding="utf-8")
    seed_sql = (domain_dir / "seed.sql").read_text(encoding="utf-8")
    conn = sqlite3.connect(":memory:")
    conn.executescript(schema_sql)
    conn.executescript(seed_sql)
    return conn


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sql_file", type=pathlib.Path)
    parser.add_argument("--domain", required=True)
    parser.add_argument("--out", required=True, type=pathlib.Path)
    args = parser.parse_args()

    conn = build_connection(args.domain)
    sql_text = args.sql_file.read_text(encoding="utf-8")
    result = run_query(conn, sql_text)
    conn.close()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"Gerado {args.out} com {len(result)} linha(s).")


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Rodar e confirmar que passa**

Run: `pytest tests/test_generate_expected.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add scripts/generate_expected.py tests/test_generate_expected.py
git commit -m "feat: add generate_expected script for building challenge fixtures"
```

---

## Task 5: GitHub Actions — roda os testes em cada PR

**Files:**
- Create: `.github/workflows/tests.yml`

**Interfaces:**
- Consumes: `requirements.txt` (Task 1), suíte de testes completa (todas as tasks anteriores e seguintes).

- [ ] **Step 1: Criar `.github/workflows/tests.yml`**

```yaml
name: Testes dos desafios

on:
  pull_request:
  push:
    branches: [main, master]

jobs:
  pytest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Instalar dependências
        run: pip install -r requirements.txt
      - name: Rodar testes
        run: pytest -v
```

- [ ] **Step 2: Verificar localmente que os mesmos comandos do workflow funcionam**

```bash
pip install -r requirements.txt
pytest -v
```

Expected: a suíte roda sem erro de configuração (os testes de desafios ainda não existem até a Task 7+, então o número de testes vai crescer nas próximas tasks — o importante aqui é confirmar que não há erro de import/setup).

- [ ] **Step 3: Commit**

```bash
git add .github/workflows/tests.yml
git commit -m "ci: run pytest on every pull request"
```

---

## Task 6: `scripts/progresso.py` — dashboard de pontos e nível

**Files:**
- Create: `scripts/progresso.py`
- Test: `tests/test_progresso.py`

**Interfaces:**
- Consumes: `meta.json` de cada pasta em `challenges/*/*/` (formato `{"topic": str, "difficulty": str, "points": int, "domain": str}`); roda `pytest <pasta>` via subprocess para saber se o desafio passa.
- Produces:
  - `LEVELS: list[tuple[int, str]]` — thresholds cumulativos de pontos e nome do nível.
  - `level_for_points(points: int) -> tuple[int, str]`
  - `render_bar(done: int, count: int, width: int = 10) -> str`
  - CLI `python scripts/progresso.py` que imprime o dashboard.

- [ ] **Step 1: Escrever os testes das funções puras (que falham)**

`tests/test_progresso.py`:
```python
from scripts.progresso import LEVELS, level_for_points, render_bar


def test_level_for_points_returns_iniciante_at_zero():
    assert level_for_points(0) == (1, "Iniciante")


def test_level_for_points_returns_correct_level_at_threshold():
    assert level_for_points(250) == (3, "Padawan SQL")


def test_level_for_points_returns_correct_level_between_thresholds():
    assert level_for_points(300) == (3, "Padawan SQL")


def test_level_for_points_returns_top_level_above_max():
    assert level_for_points(9999) == (len(LEVELS), "Lenda do SQL")


def test_render_bar_all_done():
    assert render_bar(10, 10) == "█" * 10


def test_render_bar_none_done():
    assert render_bar(0, 10) == "·" * 10


def test_render_bar_half_done():
    assert render_bar(5, 10) == "█████·····"
```

- [ ] **Step 2: Rodar e confirmar que falham**

Run: `pytest tests/test_progresso.py -v`
Expected: FAIL/ERROR — `ModuleNotFoundError: No module named 'scripts.progresso'`

- [ ] **Step 3: Implementar `scripts/progresso.py`**

```python
"""Dashboard de progresso: pontos, nível e desafios pendentes."""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent.parent
CHALLENGES_DIR = ROOT / "challenges"

LEVELS: list[tuple[int, str]] = [
    (0, "Iniciante"),
    (100, "Aprendiz de SELECT"),
    (250, "Padawan SQL"),
    (450, "Caçador de JOINs"),
    (700, "Mestre de Agregações"),
    (1000, "Arquiteto de Queries"),
    (1400, "Guru do SQL"),
    (1850, "Lenda do SQL"),
]


def level_for_points(points: int) -> tuple[int, str]:
    level_number = 1
    level_name = LEVELS[0][1]
    for index, (threshold, name) in enumerate(LEVELS, start=1):
        if points >= threshold:
            level_number = index
            level_name = name
    return level_number, level_name


def render_bar(done: int, count: int, width: int = 10) -> str:
    filled = round((done / count) * width) if count else 0
    return "█" * filled + "·" * (width - filled)


def find_challenges() -> list[pathlib.Path]:
    return sorted(CHALLENGES_DIR.glob("*/*/meta.json"))


def run_challenge_test(challenge_dir: pathlib.Path) -> bool:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", str(challenge_dir), "-q"],
        cwd=ROOT,
        capture_output=True,
    )
    return result.returncode == 0


def build_report() -> dict:
    topics: dict[str, dict] = {}
    total_points = 0
    earned_points = 0

    for meta_path in find_challenges():
        challenge_dir = meta_path.parent
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        topic = meta_path.parent.parent.name
        points = meta["points"]
        passed = run_challenge_test(challenge_dir)

        topics.setdefault(topic, {"total": 0, "earned": 0, "done": 0, "count": 0})
        topics[topic]["total"] += points
        topics[topic]["count"] += 1
        total_points += points
        if passed:
            topics[topic]["earned"] += points
            topics[topic]["done"] += 1
            earned_points += points

    return {"topics": topics, "total_points": total_points, "earned_points": earned_points}


def next_suggested_challenge() -> str | None:
    for meta_path in find_challenges():
        challenge_dir = meta_path.parent
        if not run_challenge_test(challenge_dir):
            return str(challenge_dir.relative_to(ROOT))
    return None


def main() -> None:
    report = build_report()
    level_number, level_name = level_for_points(report["earned_points"])

    print(
        f"Pontos: {report['earned_points']}/{report['total_points']}   "
        f"Nível: {level_name} (nível {level_number} de {len(LEVELS)})"
    )
    print()
    print("Progresso por tópico:")
    for topic, data in report["topics"].items():
        bar = render_bar(data["done"], data["count"])
        print(f"  [{bar}] {topic:<25} {data['done']}/{data['count']}")

    suggestion = next_suggested_challenge()
    print()
    if suggestion:
        print(f"Próximo desafio sugerido: {suggestion}")
    else:
        print("Todos os desafios disponíveis foram concluídos!")


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Rodar e confirmar que os testes de função pura passam**

Run: `pytest tests/test_progresso.py -v`
Expected: PASS (7 testes)

- [ ] **Step 5: Commit**

```bash
git add scripts/progresso.py tests/test_progresso.py
git commit -m "feat: add progresso.py dashboard script"
```

---

## Task 7: Desafio 01 — `select_tudo`

**Files:**
- Create: `challenges/01_select_basico/01_select_tudo/README.md`
- Create: `challenges/01_select_basico/01_select_tudo/meta.json`
- Create (local, não commitado): `solutions/01_select_tudo.sql`
- Create: `challenges/01_select_basico/01_select_tudo/expected_output.json` (gerado pelo script)
- Create: `challenges/01_select_basico/01_select_tudo/answer.sql`
- Create: `challenges/01_select_basico/01_select_tudo/test_answer.py`

**Interfaces:**
- Consumes: fixture `loja_db` (Task 2), `support.runner.run_query`/`assert_same_result` (Task 3), `scripts/generate_expected.py` (Task 4).

- [ ] **Step 1: Escrever o enunciado**

`challenges/01_select_basico/01_select_tudo/README.md`:
```markdown
# Desafio 01 — Select tudo

Mostre todas as colunas de todas as categorias cadastradas na loja.

**Tabela:** `categories`
```

- [ ] **Step 2: Criar `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Criar a query-solução (local, não commitada)**

`solutions/01_select_tudo.sql`:
```sql
SELECT * FROM categories;
```

- [ ] **Step 4: Gerar o gabarito**

```bash
python scripts/generate_expected.py solutions/01_select_tudo.sql \
    --domain loja \
    --out challenges/01_select_basico/01_select_tudo/expected_output.json
```

Expected: `Gerado ... com 6 linha(s).`

- [ ] **Step 5: Criar o `answer.sql` (ponto de partida do aluno)**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: Criar `test_answer.py`**

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar que falha com o `answer.sql` vazio**

Run: `pytest challenges/01_select_basico/01_select_tudo -v`
Expected: FAILED/ERROR (SQL inválido, já que `answer.sql` só tem um comentário)

- [ ] **Step 8: Validar a solução temporariamente**

Copie o conteúdo de `solutions/01_select_tudo.sql` para `answer.sql`, rode:

Run: `pytest challenges/01_select_basico/01_select_tudo -v`
Expected: PASS (confirma que o gabarito bate com a solução correta)

- [ ] **Step 9: Reverter `answer.sql` para o ponto de partida**

Volte `answer.sql` para:
```sql
-- escreva sua query aqui
```

- [ ] **Step 10: Commit**

```bash
git add challenges/01_select_basico/01_select_tudo/
git commit -m "content: add challenge 01 - select_tudo"
```

---

## Task 8: Desafio 02 — `colunas_especificas`

**Files:**
- Create: `challenges/01_select_basico/02_colunas_especificas/{README.md,meta.json,answer.sql,expected_output.json,test_answer.py}`
- Create (local, não commitado): `solutions/02_colunas_especificas.sql`

**Interfaces:**
- Consumes: mesmas interfaces da Task 7.

- [ ] **Step 1: Enunciado**

`README.md`:
```markdown
# Desafio 02 — Colunas específicas

Mostre apenas o nome e o preço de cada produto.

**Tabela:** `products`
```

- [ ] **Step 2: `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Solução**

`solutions/02_colunas_especificas.sql`:
```sql
SELECT name, price FROM products;
```

- [ ] **Step 4: Gerar gabarito**

```bash
python scripts/generate_expected.py solutions/02_colunas_especificas.sql \
    --domain loja \
    --out challenges/01_select_basico/02_colunas_especificas/expected_output.json
```

Expected: `Gerado ... com 20 linha(s).`

- [ ] **Step 5: `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: `test_answer.py`**

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar falha com stub**

Run: `pytest challenges/01_select_basico/02_colunas_especificas -v`
Expected: FAILED/ERROR

- [ ] **Step 8: Validar com a solução**

Copie `solutions/02_colunas_especificas.sql` para `answer.sql`, rode novamente.
Expected: PASS

- [ ] **Step 9: Reverter `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 10: Commit**

```bash
git add challenges/01_select_basico/02_colunas_especificas/
git commit -m "content: add challenge 02 - colunas_especificas"
```

---

## Task 9: Desafio 03 — `alias_de_coluna`

**Files:**
- Create: `challenges/01_select_basico/03_alias_de_coluna/{README.md,meta.json,answer.sql,expected_output.json,test_answer.py}`
- Create (local, não commitado): `solutions/03_alias_de_coluna.sql`

- [ ] **Step 1: Enunciado**

```markdown
# Desafio 03 — Alias de coluna

Mostre o nome do produto com o alias `produto` e o preço com o alias `preco_unitario`.

**Tabela:** `products`
```

- [ ] **Step 2: `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Solução**

```sql
SELECT name AS produto, price AS preco_unitario FROM products;
```

- [ ] **Step 4: Gerar gabarito**

```bash
python scripts/generate_expected.py solutions/03_alias_de_coluna.sql \
    --domain loja \
    --out challenges/01_select_basico/03_alias_de_coluna/expected_output.json
```

Expected: `Gerado ... com 20 linha(s).`

- [ ] **Step 5: `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: `test_answer.py`** (mesmo template da Task 7/8, ajustando `CHALLENGE_DIR` automaticamente via `__file__`)

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar falha com stub**

Run: `pytest challenges/01_select_basico/03_alias_de_coluna -v`
Expected: FAILED/ERROR

- [ ] **Step 8: Validar com a solução, depois reverter `answer.sql`**

Expected ao validar: PASS. Depois, volte `answer.sql` para o comentário padrão.

- [ ] **Step 9: Commit**

```bash
git add challenges/01_select_basico/03_alias_de_coluna/
git commit -m "content: add challenge 03 - alias_de_coluna"
```

---

## Task 10: Desafio 04 — `expressao_calculada`

**Files:**
- Create: `challenges/01_select_basico/04_expressao_calculada/{README.md,meta.json,answer.sql,expected_output.json,test_answer.py}`
- Create (local, não commitado): `solutions/04_expressao_calculada.sql`

- [ ] **Step 1: Enunciado**

```markdown
# Desafio 04 — Expressão calculada

Para cada produto, mostre o nome (alias `produto`) e o valor total em estoque
(preço vezes quantidade em estoque), com o alias `valor_em_estoque`.

**Tabela:** `products`
```

- [ ] **Step 2: `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Solução**

```sql
SELECT name AS produto, price * stock AS valor_em_estoque FROM products;
```

- [ ] **Step 4: Gerar gabarito**

```bash
python scripts/generate_expected.py solutions/04_expressao_calculada.sql \
    --domain loja \
    --out challenges/01_select_basico/04_expressao_calculada/expected_output.json
```

Expected: `Gerado ... com 20 linha(s).`

- [ ] **Step 5: `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: `test_answer.py`**

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar falha, validar com a solução, reverter**

Run: `pytest challenges/01_select_basico/04_expressao_calculada -v`
Expected na primeira vez: FAILED/ERROR. Depois de colar a solução em `answer.sql`: PASS. Reverta para o comentário padrão depois.

- [ ] **Step 8: Commit**

```bash
git add challenges/01_select_basico/04_expressao_calculada/
git commit -m "content: add challenge 04 - expressao_calculada"
```

---

## Task 11: Desafio 05 — `distinct_simples`

**Files:**
- Create: `challenges/01_select_basico/05_distinct_simples/{README.md,meta.json,answer.sql,expected_output.json,test_answer.py}`
- Create (local, não commitado): `solutions/05_distinct_simples.sql`

- [ ] **Step 1: Enunciado**

```markdown
# Desafio 05 — Distinct simples

Mostre, sem repetir, todas as cidades onde existem clientes cadastrados.

**Tabela:** `customers`
```

- [ ] **Step 2: `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Solução**

```sql
SELECT DISTINCT city FROM customers;
```

- [ ] **Step 4: Gerar gabarito**

```bash
python scripts/generate_expected.py solutions/05_distinct_simples.sql \
    --domain loja \
    --out challenges/01_select_basico/05_distinct_simples/expected_output.json
```

Expected: `Gerado ... com 9 linha(s).` (São Paulo, Rio de Janeiro, Belo Horizonte, Curitiba, Porto Alegre, Salvador, Recife, Fortaleza — São Paulo aparece 1x mesmo repetindo entre clientes, então 8 cidades distintas; conte ao rodar e confirme o número exibido pelo script).

- [ ] **Step 5: `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: `test_answer.py`**

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar falha, validar com a solução, reverter**

Run: `pytest challenges/01_select_basico/05_distinct_simples -v`

- [ ] **Step 8: Commit**

```bash
git add challenges/01_select_basico/05_distinct_simples/
git commit -m "content: add challenge 05 - distinct_simples"
```

---

## Task 12: Desafio 06 — `distinct_status_pedidos`

**Files:**
- Create: `challenges/01_select_basico/06_distinct_status_pedidos/{README.md,meta.json,answer.sql,expected_output.json,test_answer.py}`
- Create (local, não commitado): `solutions/06_distinct_status_pedidos.sql`

- [ ] **Step 1: Enunciado**

```markdown
# Desafio 06 — Distinct em status de pedidos

Mostre, sem repetir, todos os status diferentes que um pedido pode ter.

**Tabela:** `orders`
```

- [ ] **Step 2: `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Solução**

```sql
SELECT DISTINCT status FROM orders;
```

- [ ] **Step 4: Gerar gabarito**

```bash
python scripts/generate_expected.py solutions/06_distinct_status_pedidos.sql \
    --domain loja \
    --out challenges/01_select_basico/06_distinct_status_pedidos/expected_output.json
```

Expected: `Gerado ... com 3 linha(s).` (pago, pendente, cancelado)

- [ ] **Step 5: `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: `test_answer.py`**

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar falha, validar com a solução, reverter**

Run: `pytest challenges/01_select_basico/06_distinct_status_pedidos -v`

- [ ] **Step 8: Commit**

```bash
git add challenges/01_select_basico/06_distinct_status_pedidos/
git commit -m "content: add challenge 06 - distinct_status_pedidos"
```

---

## Task 13: Desafio 07 — `limit_simples`

**Files:**
- Create: `challenges/01_select_basico/07_limit_simples/{README.md,meta.json,answer.sql,expected_output.json,test_answer.py}`
- Create (local, não commitado): `solutions/07_limit_simples.sql`

- [ ] **Step 1: Enunciado**

```markdown
# Desafio 07 — Limit simples

Mostre todas as colunas dos 5 primeiros produtos cadastrados.

**Tabela:** `products`
```

- [ ] **Step 2: `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Solução**

```sql
SELECT * FROM products LIMIT 5;
```

- [ ] **Step 4: Gerar gabarito**

```bash
python scripts/generate_expected.py solutions/07_limit_simples.sql \
    --domain loja \
    --out challenges/01_select_basico/07_limit_simples/expected_output.json
```

Expected: `Gerado ... com 5 linha(s).`

- [ ] **Step 5: `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: `test_answer.py`**

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar falha, validar com a solução, reverter**

Run: `pytest challenges/01_select_basico/07_limit_simples -v`

- [ ] **Step 8: Commit**

```bash
git add challenges/01_select_basico/07_limit_simples/
git commit -m "content: add challenge 07 - limit_simples"
```

---

## Task 14: Desafio 08 — `limit_com_colunas`

**Files:**
- Create: `challenges/01_select_basico/08_limit_com_colunas/{README.md,meta.json,answer.sql,expected_output.json,test_answer.py}`
- Create (local, não commitado): `solutions/08_limit_com_colunas.sql`

- [ ] **Step 1: Enunciado**

```markdown
# Desafio 08 — Limit com colunas específicas

Mostre o nome e o email dos 3 primeiros clientes cadastrados.

**Tabela:** `customers`
```

- [ ] **Step 2: `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Solução**

```sql
SELECT name, email FROM customers LIMIT 3;
```

- [ ] **Step 4: Gerar gabarito**

```bash
python scripts/generate_expected.py solutions/08_limit_com_colunas.sql \
    --domain loja \
    --out challenges/01_select_basico/08_limit_com_colunas/expected_output.json
```

Expected: `Gerado ... com 3 linha(s).`

- [ ] **Step 5: `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: `test_answer.py`**

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar falha, validar com a solução, reverter**

Run: `pytest challenges/01_select_basico/08_limit_com_colunas -v`

- [ ] **Step 8: Commit**

```bash
git add challenges/01_select_basico/08_limit_com_colunas/
git commit -m "content: add challenge 08 - limit_com_colunas"
```

---

## Task 15: Desafio 09 — `concatenacao`

**Files:**
- Create: `challenges/01_select_basico/09_concatenacao/{README.md,meta.json,answer.sql,expected_output.json,test_answer.py}`
- Create (local, não commitado): `solutions/09_concatenacao.sql`

- [ ] **Step 1: Enunciado**

```markdown
# Desafio 09 — Concatenação de texto

Mostre uma única coluna chamada `cliente_cidade` juntando o nome do cliente
com a cidade, separados por `" - "` (exemplo: `"Ana Silva - São Paulo"`).

**Tabela:** `customers`

**Dica:** no SQLite, `||` concatena texto.
```

- [ ] **Step 2: `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Solução**

```sql
SELECT name || ' - ' || city AS cliente_cidade FROM customers;
```

- [ ] **Step 4: Gerar gabarito**

```bash
python scripts/generate_expected.py solutions/09_concatenacao.sql \
    --domain loja \
    --out challenges/01_select_basico/09_concatenacao/expected_output.json
```

Expected: `Gerado ... com 15 linha(s).`

- [ ] **Step 5: `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: `test_answer.py`**

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar falha, validar com a solução (checando os acentos de "São Paulo" no diff), reverter**

Run: `pytest challenges/01_select_basico/09_concatenacao -v`

- [ ] **Step 8: Commit**

```bash
git add challenges/01_select_basico/09_concatenacao/
git commit -m "content: add challenge 09 - concatenacao"
```

---

## Task 16: Desafio 10 — `contagem_simples`

**Files:**
- Create: `challenges/01_select_basico/10_contagem_simples/{README.md,meta.json,answer.sql,expected_output.json,test_answer.py}`
- Create (local, não commitado): `solutions/10_contagem_simples.sql`

- [ ] **Step 1: Enunciado**

```markdown
# Desafio 10 — Contagem simples

Mostre o total de produtos cadastrados na loja, em uma coluna chamada
`total_produtos`.

**Tabela:** `products`
```

- [ ] **Step 2: `meta.json`**

```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

- [ ] **Step 3: Solução**

```sql
SELECT COUNT(*) AS total_produtos FROM products;
```

- [ ] **Step 4: Gerar gabarito**

```bash
python scripts/generate_expected.py solutions/10_contagem_simples.sql \
    --domain loja \
    --out challenges/01_select_basico/10_contagem_simples/expected_output.json
```

Expected: `Gerado ... com 1 linha(s).` — `[{"total_produtos": 20}]`

- [ ] **Step 5: `answer.sql`**

```sql
-- escreva sua query aqui
```

- [ ] **Step 6: `test_answer.py`**

```python
import json
import pathlib

from support.runner import assert_same_result, run_query

CHALLENGE_DIR = pathlib.Path(__file__).parent


def test_challenge(loja_db):
    answer_sql = (CHALLENGE_DIR / "answer.sql").read_text(encoding="utf-8")
    expected = json.loads((CHALLENGE_DIR / "expected_output.json").read_text(encoding="utf-8"))
    result = run_query(loja_db, answer_sql)
    assert_same_result(result, expected, ordered=False)
```

- [ ] **Step 7: Confirmar falha, validar com a solução, reverter**

Run: `pytest challenges/01_select_basico/10_contagem_simples -v`

- [ ] **Step 8: Commit**

```bash
git add challenges/01_select_basico/10_contagem_simples/
git commit -m "content: add challenge 10 - contagem_simples"
```

---

## Task 17: Documentação de onboarding e verificação final

**Files:**
- Create: `README.md`
- Create: `docs/workflow-git.md`

**Interfaces:**
- Consumes: toda a estrutura das Tasks 1–16.

- [ ] **Step 1: Escrever `README.md`**

```markdown
# SQL Learning

Desafios de SQL com correção automática via testes (pytest) para praticar
SQL e o fluxo de trabalho com Git/GitHub.

## Como começar

```bash
git clone <url-do-repo>
cd sql-learning
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Como resolver um desafio

1. Veja a lista de pastas em `challenges/`. Cada uma tem um `README.md` com o
   enunciado.
2. Edite o arquivo `answer.sql` da pasta do desafio com a sua query.
3. Rode o teste daquele desafio:

```bash
pytest challenges/01_select_basico/01_select_tudo -v
```

4. Quando passar, siga o fluxo descrito em `docs/workflow-git.md` para subir
   sua solução via Pull Request.

## Ver seu progresso

```bash
python scripts/progresso.py
```

Mostra pontos, nível e quais tópicos ainda faltam.

## Rodar todos os testes

```bash
pytest
```
```

- [ ] **Step 2: Escrever `docs/workflow-git.md`**

```markdown
# Fluxo de trabalho com Git

Para cada desafio que você for resolver:

1. Atualize sua branch principal:

   ```bash
   git checkout main
   git pull
   ```

2. Crie uma branch nova com o nome do desafio:

   ```bash
   git checkout -b desafio-01-select-tudo
   ```

3. Edite o `answer.sql` do desafio.

4. Rode o teste localmente até passar:

   ```bash
   pytest challenges/01_select_basico/01_select_tudo -v
   ```

5. Adicione e comite sua mudança:

   ```bash
   git add challenges/01_select_basico/01_select_tudo/answer.sql
   git commit -m "resolve desafio 01 - select tudo"
   ```

6. Suba sua branch:

   ```bash
   git push -u origin desafio-01-select-tudo
   ```

7. Abra um Pull Request no GitHub da sua branch para a `main`. O GitHub
   Actions vai rodar os testes automaticamente e mostrar ✅ ou ❌ no PR.

8. Aguarde a revisão. Se pedirem ajustes, edite o `answer.sql` de novo, comite
   e suba (`git push`) na mesma branch — o PR atualiza automaticamente.
```

- [ ] **Step 3: Rodar a suíte completa e confirmar o estado esperado**

Run: `pytest -v`
Expected: os testes de infraestrutura (`tests/test_fixtures.py`, `tests/test_runner.py`, `tests/test_generate_expected.py`, `tests/test_progresso.py`) PASSAM; os 10 testes em `challenges/01_select_basico/*/test_answer.py` FALHAM (cada `answer.sql` está no estado inicial `-- escreva sua query aqui`).

- [ ] **Step 4: Rodar o dashboard e confirmar o placar inicial**

Run: `python scripts/progresso.py`
Expected:
```
Pontos: 0/100   Nível: Iniciante (nível 1 de 8)

Progresso por tópico:
  [··········] select_basico             0/10

Próximo desafio sugerido: challenges/01_select_basico/01_select_tudo
```

- [ ] **Step 5: Commit**

```bash
git add README.md docs/workflow-git.md
git commit -m "docs: add onboarding README and git workflow guide"
```
