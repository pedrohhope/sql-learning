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
