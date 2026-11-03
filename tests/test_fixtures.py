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


def test_escola_db_has_expected_row_counts(escola_db):
    counts = {}
    for table in ["classes", "teachers", "courses", "students", "enrollments", "grades"]:
        cursor = escola_db.execute(f"SELECT COUNT(*) FROM {table}")
        counts[table] = cursor.fetchone()[0]

    assert counts == {
        "classes": 4,
        "teachers": 6,
        "courses": 8,
        "students": 25,
        "enrollments": 143,
        "grades": 500,
    }


def test_streaming_db_has_expected_row_counts(streaming_db):
    counts = {}
    for table in ["users", "artists", "tracks", "plays"]:
        cursor = streaming_db.execute(f"SELECT COUNT(*) FROM {table}")
        counts[table] = cursor.fetchone()[0]

    assert counts == {
        "users": 20,
        "artists": 8,
        "tracks": 32,
        "plays": 828,
    }


def test_eventos_db_has_expected_row_counts(eventos_db):
    counts = {}
    for table in ["app_users", "events"]:
        cursor = eventos_db.execute(f"SELECT COUNT(*) FROM {table}")
        counts[table] = cursor.fetchone()[0]

    assert counts == {
        "app_users": 30,
        "events": 1168,
    }


def test_logistica_db_has_expected_row_counts(logistica_db):
    counts = {}
    for table in ["customers", "orders", "deliveries"]:
        cursor = logistica_db.execute(f"SELECT COUNT(*) FROM {table}")
        counts[table] = cursor.fetchone()[0]

    assert counts == {
        "customers": 26,
        "orders": 56,
        "deliveries": 50,
    }


def test_varejo_db_has_expected_row_counts(varejo_db):
    counts = {}
    for table in ["dim_date", "dim_store", "dim_product", "fact_sales", "stg_sales"]:
        cursor = varejo_db.execute(f"SELECT COUNT(*) FROM {table}")
        counts[table] = cursor.fetchone()[0]

    assert counts == {
        "dim_date": 181,
        "dim_store": 6,
        "dim_product": 19,
        "fact_sales": 2135,
        "stg_sales": 15,
    }


def test_saas_db_has_expected_row_counts(saas_db):
    counts = {}
    for table in ["customers", "subscriptions", "payments", "months"]:
        cursor = saas_db.execute(f"SELECT COUNT(*) FROM {table}")
        counts[table] = cursor.fetchone()[0]

    assert counts == {
        "customers": 38,
        "subscriptions": 47,
        "payments": 334,
        "months": 18,
    }
