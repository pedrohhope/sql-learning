# Desafio 06 — Variação mensal de minutos por plano

Para cada plano (`free`/`premium`) e mês, compare os minutos ouvidos com o mês anterior:

| coluna | conteúdo |
|---|---|
| `plano` | plano do usuário |
| `mes` | `AAAA-MM` |
| `minutos` | `SUM(seconds_played) / 60.0`, com `ROUND(..., 2)` |
| `minutos_mes_anterior` | minutos do mês anterior **do mesmo plano**, `ROUND(..., 2)` (`NULL` em janeiro) |
| `variacao_pct` | `100.0 * (atual - anterior) / anterior`, com `ROUND(..., 2)` |

Use os valores **sem arredondar** na conta da variação. Ordene por `plano` e `mes`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `plays`, `users`

**Dica:** `LAG(minutos) OVER (PARTITION BY plano ORDER BY mes)` traz o valor da linha anterior do mesmo grupo. `STRFTIME('%Y-%m', played_at)` extrai o mês.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **Datas**: [exemplos na referência](../../../docs/referencia-sql.md#datas-date-strftime-e-julianday)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **LAG e LEAD**: [exemplos na referência](../../../docs/referencia-sql.md#lag-e-lead)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
