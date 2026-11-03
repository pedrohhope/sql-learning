# Desafio 08 — Ticket médio por dia da semana

Mostre o desempenho de cada dia da semana:

| coluna | conteúdo |
|---|---|
| `dia_semana` | `dim_date.day_name` |
| `vendas` | linhas da fato |
| `itens` | soma de `quantity` |
| `ticket_medio` | média de `total_amount`, `ROUND(..., 2)` |

Ordene pela ordem da semana (`day_of_week`: domingo = 0 ... sábado = 6).

**A ordem das linhas importa** neste desafio.

**Tabelas:** `fact_sales`, `dim_date`

**Dica:** Dá para ordenar por uma coluna que não está no `SELECT`, desde que ela esteja no `GROUP BY`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **Esquema estrela e SCD tipo 2**: [exemplos na referência](../../../docs/referencia-sql.md#esquema-estrela-e-scd-tipo-2)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
