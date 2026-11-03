-- Esquema estrela: uma tabela fato (fact_sales) cercada de dimensões.
-- dim_product é uma SCD tipo 2: cada mudança de preço/categoria gera uma nova
-- linha (nova product_key) com o período de validade [valid_from, valid_to].
CREATE TABLE dim_date (
    date_key INTEGER PRIMARY KEY,      -- AAAAMMDD
    full_date TEXT NOT NULL,
    year INTEGER NOT NULL,
    quarter INTEGER NOT NULL,
    month INTEGER NOT NULL,
    month_name TEXT NOT NULL,
    day_of_week INTEGER NOT NULL,      -- 0 = domingo ... 6 = sábado
    day_name TEXT NOT NULL,
    is_weekend INTEGER NOT NULL        -- 1 = sábado/domingo
);

CREATE TABLE dim_store (
    store_key INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    region TEXT NOT NULL
);

CREATE TABLE dim_product (
    product_key INTEGER PRIMARY KEY,   -- chave substituta (muda a cada versão)
    product_id TEXT NOT NULL,          -- chave natural (código do produto)
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL,
    valid_from TEXT NOT NULL,          -- inclusive
    valid_to TEXT NOT NULL,            -- inclusive; '9999-12-31' = versão atual
    is_current INTEGER NOT NULL
);

CREATE TABLE fact_sales (
    sale_id INTEGER PRIMARY KEY,
    date_key INTEGER NOT NULL REFERENCES dim_date(date_key),
    store_key INTEGER NOT NULL REFERENCES dim_store(store_key),
    product_key INTEGER NOT NULL REFERENCES dim_product(product_key),
    quantity INTEGER NOT NULL,
    total_amount REAL NOT NULL
);

-- Área de staging: vendas que chegaram do PDV e ainda não foram carregadas
-- na fato. Só têm a chave natural do produto.
CREATE TABLE stg_sales (
    staging_id INTEGER PRIMARY KEY,
    sale_date TEXT NOT NULL,
    store_key INTEGER NOT NULL,
    product_id TEXT NOT NULL,
    quantity INTEGER NOT NULL
);
