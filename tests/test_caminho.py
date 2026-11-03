from scripts.caminho import etapas, limpar, separar


def tipos(sql):
    return [e["tipo"] for e in etapas(sql)]


def test_ordem_logica_das_etapas():
    sql = """SELECT c.name, COUNT(*) AS n
             FROM customers c
             INNER JOIN orders o ON o.customer_id = c.id
             LEFT JOIN order_items oi ON oi.order_id = o.id
             WHERE o.status <> 'cancelado'
             GROUP BY c.name
             HAVING COUNT(*) > 1
             ORDER BY n DESC
             LIMIT 3;"""

    assert tipos(sql) == ["from", "join", "join", "where", "group", "having", "order", "limit"]
    assert [e["titulo"] for e in etapas(sql)][1:3] == ["INNER JOIN", "LEFT JOIN"]


def test_ultima_etapa_e_a_query_inteira():
    sql = "SELECT name FROM products WHERE price > 100 ORDER BY name"
    es = etapas(sql)

    assert es[-1]["final"] is True
    assert es[-1]["sql"] == sql
    assert sum(1 for e in es if e.get("final")) == 1


def test_ctes_viram_etapas_antes_da_query_principal():
    sql = """WITH caros AS (SELECT * FROM products WHERE price > 100),
             por_cat AS (SELECT category_id, COUNT(*) AS n FROM caros GROUP BY category_id)
             SELECT * FROM por_cat"""
    es = etapas(sql)

    assert [e["titulo"] for e in es[:2]] == ["CTE caros", "CTE por_cat"]
    assert es[0]["sql"].rstrip().endswith("SELECT * FROM caros")
    assert es[2]["tipo"] == "from"


def test_palavras_dentro_de_parenteses_e_strings_nao_quebram_etapas():
    sql = """SELECT (SELECT MAX(price) FROM products WHERE id = 1) AS m, 'FROM x WHERE y' AS t
             FROM categories"""

    assert tipos(sql) == ["from", "select"]


def test_comentarios_sao_ignorados():
    assert limpar("SELECT 1 -- WHERE nada\n/* GROUP BY */ FROM t;") == "SELECT 1 \n FROM t"


def test_formas_nao_suportadas_viram_so_o_resultado():
    for sql in ["SELECT 1 UNION ALL SELECT 2", "SELECT 1 + 1", "PRAGMA table_info(t)"]:
        assert separar(sql) is None
        assert tipos(sql) == ["resultado"]
