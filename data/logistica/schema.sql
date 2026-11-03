-- Dados vindos de sistemas diferentes, SEM limpeza: há duplicatas, nulos,
-- textos inconsistentes e datas em dois formatos. Não confie neles!
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    city TEXT,
    created_at TEXT
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    total REAL
);

CREATE TABLE deliveries (
    id INTEGER PRIMARY KEY,
    order_id INTEGER,
    carrier TEXT,
    shipped_at TEXT,
    delivered_at TEXT
);
