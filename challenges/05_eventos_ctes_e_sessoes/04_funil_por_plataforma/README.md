# Desafio 04 — Funil por plataforma (matriz)

Monte o funil em formato de **matriz**: uma linha por plataforma, uma coluna por etapa,
contando usuários **distintos** que tiveram o evento:

`plataforma`, `abriram`, `viram_produto`, `carrinho`, `checkout`, `compraram`, `conversao_pct`

`conversao_pct` = `100.0 * compraram / abriram`, com `ROUND(..., 2)`. Ordene por `plataforma`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `events`, `app_users`

**Dica:** `COUNT(DISTINCT CASE WHEN e.event_type = 'purchase' THEN e.user_id END)` conta usuários distintos só daquela etapa (o `CASE` sem `ELSE` vira `NULL`, que o `COUNT` ignora).

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
