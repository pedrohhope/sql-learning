# Desafio 03 — Receita mensal e participação no semestre

Mostre a receita de cada mês e quanto ela representa do semestre inteiro:

| coluna | conteúdo |
|---|---|
| `mes` | número do mês (`dim_date.month`) |
| `nome_mes` | `dim_date.month_name` |
| `receita` | `ROUND(SUM(total_amount), 2)` |
| `pct_do_semestre` | `100.0 * receita do mês / receita total`, `ROUND(..., 2)` |

Ordene por `mes`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `fact_sales`, `dim_date`

**Dica:** O total do semestre sem subquery: `SUM(SUM(f.total_amount)) OVER ()` — a window sem `PARTITION` olha todas as linhas do resultado agrupado.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **Agregações com OVER**: [exemplos na referência](../../../docs/referencia-sql.md#agregações-com-over)
- **Esquema estrela e SCD tipo 2**: [exemplos na referência](../../../docs/referencia-sql.md#esquema-estrela-e-scd-tipo-2)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
