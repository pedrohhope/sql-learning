-- Empresa de software por assinatura. Datas de assinatura são sempre o
-- primeiro dia do mês. Uma assinatura está ATIVA no mês M quando
-- start_date <= M e (end_date IS NULL ou end_date > M)  -> end_date é exclusivo.
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    company TEXT NOT NULL,
    segment TEXT NOT NULL,
    country TEXT NOT NULL,
    signup_date TEXT NOT NULL
);

CREATE TABLE subscriptions (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    plan TEXT NOT NULL,
    mrr REAL NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT
);

CREATE TABLE payments (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    paid_at TEXT NOT NULL,
    amount REAL NOT NULL,
    status TEXT NOT NULL
);

-- Calendário: um registro por mês analisado (jan/2024 a jun/2025).
CREATE TABLE months (
    month_start TEXT PRIMARY KEY
);
