# Desafio 03 — Crescimento do MRR

A partir do MRR mensal (mesma regra do desafio "MRR mês a mês"), calcule a variação
em relação ao mês anterior:

| coluna | conteúdo |
|---|---|
| `mes` | `month_start` |
| `mrr` | MRR do mês, `ROUND(..., 2)` |
| `mrr_mes_anterior` | MRR do mês anterior (`NULL` no primeiro mês) |
| `crescimento_pct` | `100.0 * (mrr - anterior) / anterior`, `ROUND(..., 2)` (`NULL` se o anterior for `NULL` ou `0`) |

Ordene por `mes`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `months`, `subscriptions`

**Dica:** Coloque o MRR mensal numa CTE e use `LAG(mrr) OVER (ORDER BY mes)`. Para não dividir por zero: `NULLIF(anterior, 0)`.

## Para consultar

- **LEFT JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#left-join)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **LAG e LEAD**: [exemplos na referência](../../../docs/referencia-sql.md#lag-e-lead)
- **Métricas de produto**: [exemplos na referência](../../../docs/referencia-sql.md#métricas-de-produto)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
