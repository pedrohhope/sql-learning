# Referência SQL com exemplos

Um exemplo curto de cada recurso usado nos desafios. **Todos os exemplos rodam
no banco `loja`** e nenhum resolve um desafio — servem para lembrar a sintaxe e
os erros mais comuns. Para testar, cole num editor do painel (`python
scripts/painel.py`) ou no `sqlite3`.

Os links "Documentação" levam ao tutorial de SQL do **W3Schools** (em inglês, com
exemplos curtos e fáceis de ler). Onde o W3Schools não cobre o assunto (window
functions, CTEs, subqueries, `CROSS JOIN`, funções de data do SQLite) o link vai
para a documentação oficial do **SQLite**, que é o banco usado aqui. Os exemplos do
W3Schools usam MySQL ou SQL Server: o conceito é o mesmo, mas a sintaxe pode
mudar (por exemplo `LIMIT` no lugar de `TOP`). Os conceitos funcionam igual no
PostgreSQL, BigQuery, Snowflake etc., com pequenas diferenças de funções de data e texto.

**Índice:**
[SELECT, ORDER BY e LIMIT](#select-order-by-e-limit) ·
[WHERE](#where-filtros) ·
[INNER JOIN](#inner-join) ·
[LEFT JOIN](#left-join) ·
[CROSS JOIN](#cross-join) ·
[GROUP BY](#group-by-count-sum-e-avg) ·
[HAVING](#having) ·
[CASE WHEN e matrizes](#case-when-e-matrizes) ·
[NULL](#null-coalesce-e-nullif) ·
[Texto](#texto-trim-lower-upper-e-substr) ·
[Datas](#datas-date-strftime-e-julianday) ·
[ROUND e divisão](#round-e-divisão-inteira) ·
[Subqueries](#subqueries-e-exists) ·
[WITH](#with-cte) ·
[WITH RECURSIVE](#with-recursive) ·
[ROW_NUMBER e RANK](#row_number-rank-e-dense_rank) ·
[Agregações com OVER](#agregações-com-over) ·
[LAG e LEAD](#lag-e-lead) ·
[NTILE](#ntile) ·
[UNION ALL](#union-all) ·
[Padrões de engenharia de dados](#padrões-de-engenharia-de-dados) ·
[Ferramentas](#ferramentas)

## SELECT, ORDER BY e LIMIT

Escolhe colunas, dá nome com `AS`, ordena e corta.

```sql
SELECT name AS produto, price AS preco
FROM products
ORDER BY price DESC, name
LIMIT 3;
```

**Cuidado:** sem `ORDER BY` a ordem das linhas não é garantida. Em empates, coloque
um segundo critério (`, name`) para a ordem ser sempre a mesma.

Documentação: [SELECT](https://www.w3schools.com/sql/sql_select.asp) ·
[ORDER BY](https://www.w3schools.com/sql/sql_orderby.asp) ·
[LIMIT](https://www.w3schools.com/sql/sql_top.asp)

## WHERE: filtros

Filtra **linha a linha**, antes de qualquer agrupamento.

```sql
SELECT name, city
FROM customers
WHERE city IN ('São Paulo', 'Curitiba')
  AND signup_date BETWEEN '2023-01-01' AND '2023-06-30'
  AND email LIKE '%@email.com';
```

**Cuidado:** `= NULL` nunca é verdadeiro — use `IS NULL`. `BETWEEN` inclui as duas pontas.

Documentação: [WHERE](https://www.w3schools.com/sql/sql_where.asp) ·
[IN](https://www.w3schools.com/sql/sql_in.asp) ·
[BETWEEN](https://www.w3schools.com/sql/sql_between.asp) ·
[LIKE](https://www.w3schools.com/sql/sql_like.asp)

## INNER JOIN

Junta linhas de duas tabelas que **casam** na condição do `ON`. Quem não tem par some.

```sql
SELECT p.name AS produto, c.name AS categoria
FROM products p
INNER JOIN categories c ON c.id = p.category_id
WHERE c.name = 'Livros';
```

**Cuidado:** se uma linha tem 3 pares, ela vira 3 linhas. Depois de juntar
`orders` com `order_items`, cada pedido aparece uma vez **por item** — por isso
`COUNT(*)` passa a contar itens e você precisa de `COUNT(DISTINCT o.id)`.

Documentação: [INNER JOIN](https://www.w3schools.com/sql/sql_join_inner.asp)

## LEFT JOIN

Mantém **todas** as linhas da tabela da esquerda; quando não há par, as colunas da
direita vêm `NULL`. É o jeito de achar "quem não tem".

```sql
-- clientes que nunca fizeram pedido
SELECT c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL;
```

**Cuidado:** um filtro sobre a tabela da direita no `WHERE` (ex.: `WHERE o.status = 'pago'`)
apaga as linhas sem par e transforma o LEFT JOIN num INNER JOIN. Para manter, coloque
a condição no `ON`.

Documentação: [LEFT JOIN](https://www.w3schools.com/sql/sql_join_left.asp)

## CROSS JOIN

Todas as combinações: cada linha da esquerda com cada linha da direita (6 categorias ×
15 clientes = 90 linhas). Útil para montar uma **grade completa** e depois preencher com
`LEFT JOIN`.

```sql
SELECT c.name AS categoria, s.status
FROM categories c
CROSS JOIN (SELECT DISTINCT status FROM orders) s
ORDER BY categoria, s.status;
```

Documentação: [CROSS JOIN no SQLite](https://www.sqlite.org/lang_select.html)

## GROUP BY, COUNT, SUM e AVG

Junta as linhas em grupos e calcula **uma linha por grupo**.

```sql
SELECT city AS cidade,
       COUNT(*) AS clientes,
       MIN(signup_date) AS primeiro_cadastro
FROM customers
GROUP BY city;
```

**Cuidado:** toda coluna do `SELECT` que não é agregação deve estar no `GROUP BY`.
`COUNT(*)` conta linhas; `COUNT(coluna)` ignora `NULL`; `COUNT(DISTINCT coluna)`
conta valores diferentes.

Documentação: [GROUP BY](https://www.w3schools.com/sql/sql_groupby.asp) ·
[COUNT](https://www.w3schools.com/sql/sql_count.asp) ·
[SUM](https://www.w3schools.com/sql/sql_sum.asp) ·
[AVG](https://www.w3schools.com/sql/sql_avg.asp)

## HAVING

Filtra **grupos**, depois da agregação. `WHERE` filtra linhas antes; `HAVING` filtra
o resultado do `GROUP BY`.

```sql
SELECT city AS cidade, COUNT(*) AS clientes
FROM customers
GROUP BY city
HAVING COUNT(*) >= 2;
```

Documentação: [HAVING](https://www.w3schools.com/sql/sql_having.asp)

## CASE WHEN e matrizes

`CASE` escolhe um valor por condição. Dentro de uma agregação, transforma **linhas em
colunas** (tabela pivô / matriz).

```sql
-- uma linha por cidade, uma coluna por faixa de preço dos produtos comprados
SELECT c.city AS cidade,
       SUM(CASE WHEN oi.unit_price < 100 THEN oi.quantity ELSE 0 END) AS itens_baratos,
       SUM(CASE WHEN oi.unit_price >= 100 THEN oi.quantity ELSE 0 END) AS itens_caros
FROM customers c
INNER JOIN orders o ON o.customer_id = c.id
INNER JOIN order_items oi ON oi.order_id = o.id
GROUP BY c.city;
```

**Cuidado:** sem `ELSE`, o `CASE` devolve `NULL`. Para somar/contar use `ELSE 0`;
para pegar um valor com `MAX`/`AVG` (e deixar a célula vazia quando não houver),
deixe sem `ELSE`.

Documentação: [CASE](https://www.w3schools.com/sql/sql_case.asp)

## NULL, COALESCE e NULLIF

`NULL` é "não sei". Qualquer conta com `NULL` dá `NULL`, e comparações com `NULL`
nunca são verdadeiras.

```sql
SELECT name,
       COALESCE(NULL, city, 'sem cidade') AS cidade,   -- primeiro valor não nulo
       100.0 / NULLIF(0, 0) AS divisao_segura          -- NULLIF(x, 0) evita dividir por zero
FROM customers
LIMIT 2;
```

Documentação: [valores NULL](https://www.w3schools.com/sql/sql_null_values.asp) ·
[COALESCE](https://www.w3schools.com/sql/func_mysql_coalesce.asp) ·
[NULLIF](https://www.w3schools.com/sql/func_mysql_nullif.asp)

## Texto: TRIM, LOWER, UPPER e SUBSTR

```sql
SELECT '  Ana  ' AS original,
       TRIM('  Ana  ') AS sem_espacos,
       LOWER('ANA@Email.com') AS minusculo,
       UPPER(SUBSTR('curitiba', 1, 1)) || SUBSTR('curitiba', 2) AS capitalizado,
       SUBSTR('25/12/2024', 7, 4) AS ano;
```

**Cuidado:** no SQLite, `LOWER`/`UPPER` só mudam letras sem acento (`'SÃO'` vira `'sÃo'`).
`||` concatena texto.

Documentação: [TRIM](https://www.w3schools.com/sql/func_mysql_trim.asp) ·
[LOWER](https://www.w3schools.com/sql/func_mysql_lower.asp) ·
[UPPER](https://www.w3schools.com/sql/func_mysql_upper.asp) ·
[SUBSTR](https://www.w3schools.com/sql/func_mysql_substr.asp)

## Datas: DATE, STRFTIME e JULIANDAY

No SQLite datas são texto no formato `AAAA-MM-DD` (ou `AAAA-MM-DD HH:MM:SS`). Nesse
formato a ordem alfabética é a ordem cronológica, então `<`, `>` e `BETWEEN` funcionam.

```sql
SELECT order_date,
       STRFTIME('%Y-%m', order_date) AS mes,
       DATE(order_date, '+1 month') AS mes_seguinte,
       DATE(order_date, '-1 day') AS dia_anterior,
       JULIANDAY('2023-10-31') - JULIANDAY(order_date) AS dias_ate_fim_do_mes
FROM orders
LIMIT 3;
```

**Cuidado:** para diferença em **minutos ou horas**, prefira
`(STRFTIME('%s', fim) - STRFTIME('%s', inicio)) / 60.0` — é exato, sem casas
decimais estranhas.

Documentação: [datas no SQL](https://www.w3schools.com/sql/sql_dates.asp) ·
[STRFTIME e JULIANDAY (só no SQLite)](https://www.sqlite.org/lang_datefunc.html)

## ROUND e divisão inteira

```sql
SELECT 7 / 2 AS inteira,             -- 3   (inteiro / inteiro = inteiro!)
       7 / 2.0 AS decimal,           -- 3.5
       ROUND(100.0 * 7 / 9, 2) AS pct;  -- 77.78
```

**Cuidado:** para percentual, multiplique por `100.0` (com ponto) **antes** de
dividir. E arredonde só no final: somar valores já arredondados acumula erro.

Documentação: [ROUND](https://www.w3schools.com/sql/func_mysql_round.asp)

## Subqueries e EXISTS

Uma query dentro de outra: no `FROM` (como tabela), no `WHERE` (como lista ou valor)
ou com `EXISTS` (só pergunta "existe alguma linha?").

```sql
-- produtos mais caros que a média
SELECT name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products);

-- categorias que têm pelo menos um produto vendido
SELECT name
FROM categories c
WHERE EXISTS (
    SELECT 1 FROM products p INNER JOIN order_items oi ON oi.product_id = p.id
    WHERE p.category_id = c.id
);
```

Documentação: [EXISTS](https://www.w3schools.com/sql/sql_exists.asp) ·
[subqueries no SQLite](https://www.sqlite.org/lang_expr.html#subquery_expressions)

## WITH (CTE)

Dá **nome** a um resultado intermediário. Deixa a query legível em passos — o jeito
padrão de escrever SQL em pipelines de dados.

```sql
WITH gasto_por_cliente AS (
    SELECT o.customer_id, SUM(oi.quantity * oi.unit_price) AS gasto
    FROM orders o
    INNER JOIN order_items oi ON oi.order_id = o.id
    GROUP BY o.customer_id
),
media AS (
    SELECT AVG(gasto) AS media FROM gasto_por_cliente
)
SELECT c.name, ROUND(g.gasto, 2) AS gasto
FROM gasto_por_cliente g
CROSS JOIN media m
INNER JOIN customers c ON c.id = g.customer_id
WHERE g.gasto > m.media;
```

Documentação: [WITH](https://www.sqlite.org/lang_with.html)

## WITH RECURSIVE

Uma CTE que chama a si mesma — muito usada para **gerar calendários** (uma linha por
dia), sequências e percorrer hierarquias.

```sql
WITH RECURSIVE dias(dia) AS (
    SELECT '2023-10-01'
    UNION ALL
    SELECT DATE(dia, '+1 day') FROM dias WHERE dia < '2023-10-07'
)
SELECT d.dia, COUNT(o.id) AS pedidos
FROM dias d
LEFT JOIN orders o ON o.order_date = d.dia
GROUP BY d.dia;
```

**Cuidado:** sempre tenha uma condição de parada no `WHERE` da parte recursiva.

Documentação: [CTE recursiva](https://www.sqlite.org/lang_with.html)

## ROW_NUMBER, RANK e DENSE_RANK

Window functions calculam algo "olhando" outras linhas **sem agrupar** o resultado.
`PARTITION BY` reinicia a conta a cada grupo.

```sql
SELECT c.name AS categoria, p.name AS produto, p.price,
       ROW_NUMBER() OVER (PARTITION BY p.category_id ORDER BY p.price DESC, p.name) AS n,
       RANK()       OVER (ORDER BY p.price DESC) AS rank_geral,
       DENSE_RANK() OVER (ORDER BY p.price DESC) AS dense_geral
FROM products p
INNER JOIN categories c ON c.id = p.category_id;
```

**Top N por grupo:** calcule o `ROW_NUMBER` numa CTE e filtre `WHERE n <= 3` fora dela
— window function não pode ir direto no `WHERE`. Em empates, `RANK` pula números
(1, 1, 3) e `DENSE_RANK` não (1, 1, 2).

Documentação: [window functions](https://www.sqlite.org/windowfunctions.html) ·
[funções embutidas](https://www.sqlite.org/windowfunctions.html#built_in_window_functions)

## Agregações com OVER

`SUM`, `AVG`, `COUNT`... com `OVER` viram window functions: total acumulado, total do
grupo ao lado de cada linha, média móvel.

```sql
SELECT order_date,
       COUNT(*) AS pedidos_no_dia,
       SUM(COUNT(*)) OVER (ORDER BY order_date) AS acumulado,
       AVG(COUNT(*)) OVER (ORDER BY order_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS media_3_linhas,
       SUM(COUNT(*)) OVER () AS total_geral
FROM orders
GROUP BY order_date;
```

**Cuidado:** a window roda **depois** do `WHERE`. Se você filtrar o período no mesmo
`SELECT`, as linhas de fora somem antes do cálculo — calcule numa CTE e filtre depois.

Documentação: [frames (ROWS BETWEEN)](https://www.sqlite.org/windowfunctions.html#frame_specifications) ·
[PARTITION BY](https://www.sqlite.org/windowfunctions.html#the_partition_by_clause)

## LAG e LEAD

Trazem o valor da linha **anterior** (`LAG`) ou **seguinte** (`LEAD`) para a linha atual.

```sql
SELECT customer_id, order_date,
       LAG(order_date)  OVER (PARTITION BY customer_id ORDER BY order_date, id) AS pedido_anterior,
       LEAD(order_date) OVER (PARTITION BY customer_id ORDER BY order_date, id) AS proximo_pedido
FROM orders;
```

Documentação: [funções embutidas](https://www.sqlite.org/windowfunctions.html#built_in_window_functions)

## NTILE

Reparte as linhas ordenadas em N baldes do mesmo tamanho (quartis, decis...).

```sql
SELECT name, price, NTILE(4) OVER (ORDER BY price DESC, name) AS quartil
FROM products;
```

Documentação: [funções embutidas](https://www.sqlite.org/windowfunctions.html#built_in_window_functions)

## UNION ALL

Empilha resultados com as **mesmas colunas**. `UNION ALL` mantém tudo; `UNION` remove
duplicadas (e é mais lento).

```sql
SELECT 'clientes' AS tabela, COUNT(*) AS linhas FROM customers
UNION ALL
SELECT 'pedidos', COUNT(*) FROM orders
ORDER BY tabela;
```

Documentação: [UNION ALL](https://www.w3schools.com/sql/sql_union_all.asp) ·
[UNION](https://www.w3schools.com/sql/sql_union.asp)

## Padrões de engenharia de dados

Receitas que aparecem o tempo todo em pipelines e entrevistas.

### Deduplicação

Fique com **uma** linha por chave escolhendo qual pelo `ORDER BY` da window.

```sql
-- último pedido de cada cliente
WITH numerados AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC, id DESC) AS n
    FROM orders
)
SELECT id, customer_id, order_date FROM numerados WHERE n = 1;
```

Normalize antes de comparar: `LOWER(TRIM(email))`.

### Gaps and islands

Sequências de valores consecutivos (dias seguidos, números seguidos): em uma sequência,
`valor - ROW_NUMBER()` é constante — esse valor identifica a "ilha".

```sql
WITH dias AS (SELECT DISTINCT order_date AS dia FROM orders)
SELECT MIN(dia) AS inicio, MAX(dia) AS fim, COUNT(*) AS dias_seguidos
FROM (SELECT dia, JULIANDAY(dia) - ROW_NUMBER() OVER (ORDER BY dia) AS ilha FROM dias)
GROUP BY ilha;
```

### Sessionização

Agrupar eventos em sessões por tempo parado: (1) `LAG` do horário anterior; (2) marque
`1` quando o intervalo passa do limite; (3) `SUM(...) OVER (ORDER BY ...)` dessa marca
vira o número da sessão. É a mesma ideia do gaps and islands, com tempo.

### Esquema estrela e SCD tipo 2

Num data warehouse a **fato** guarda os eventos (vendas) com chaves e números, e as
**dimensões** guardam os atributos (data, loja, produto). Numa **SCD tipo 2**, cada
mudança de um atributo gera uma nova linha na dimensão, com período de validade — para
achar a versão certa use `data BETWEEN valid_from AND valid_to`, nunca só "a atual".

Leitura: [esquema estrela](https://en.wikipedia.org/wiki/Star_schema) ·
[SCD tipo 2 (Kimball Group)](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-2/) ·
[técnicas de modelagem dimensional (Kimball Group)](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/) ·
[slowly changing dimension](https://en.wikipedia.org/wiki/Slowly_changing_dimension)

### Métricas de produto

MRR, churn, retenção por coorte: quase sempre começam por uma tabela "cliente ativo em
cada mês" (calendário × assinaturas, juntando por **intervalo**:
`inicio <= mes AND (fim IS NULL OR fim > mes)`). Depois é `GROUP BY` mês e `LAG`.

Leitura: [churn rate](https://en.wikipedia.org/wiki/Churn_rate) ·
[análise de coorte](https://en.wikipedia.org/wiki/Cohort_analysis)

## Ferramentas

- **Painel do projeto** — `python scripts/painel.py`: roda a query, compara com o
  esperado e mostra o caminho dos dados etapa por etapa.
- **[DB Browser for SQLite](https://sqlitebrowser.org/)** — programa gratuito (Windows,
  Mac, Linux) para abrir um banco SQLite, ver as tabelas e rodar queries com interface
  gráfica. Para usar com os bancos daqui, crie um banco novo e rode o `schema.sql` e o
  `seed.sql` do domínio na aba *Execute SQL*.
- **[sqlite3 (linha de comando)](https://www.sqlite.org/cli.html)** — o terminal oficial
  do SQLite. `.read data/loja/schema.sql`, `.read data/loja/seed.sql` e depois
  `.mode table` para ver os resultados em tabela.
- **[Tutorial de SQL do W3Schools](https://www.w3schools.com/sql/)** — explicações curtas
  com exemplos, em inglês. Os exemplos são de MySQL/SQL Server: confira a sintaxe no SQLite.
- **[Documentação do SQLite](https://www.sqlite.org/lang.html)** — a referência completa
  da linguagem.
