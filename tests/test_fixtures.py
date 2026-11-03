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
