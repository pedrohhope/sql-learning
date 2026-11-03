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
