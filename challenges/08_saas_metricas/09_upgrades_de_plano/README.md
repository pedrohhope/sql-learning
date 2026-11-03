# Desafio 09 — Upgrades de plano

Um **upgrade** acontece quando uma assinatura termina e a **próxima assinatura do mesmo
cliente** (por `start_date`) começa exatamente no `end_date` dela, com `mrr` maior.

| coluna | conteúdo |
|---|---|
| `empresa` | `customers.company` |
| `plano_anterior` | plano da assinatura que terminou |
| `plano_novo` | plano da seguinte |
| `mes_upgrade` | `start_date` da nova |
| `aumento_mrr` | `mrr novo - mrr anterior` |

Ordene por `mes_upgrade` e depois `empresa`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `subscriptions`, `customers`

**Dica:** `LEAD(plan)`, `LEAD(mrr)` e `LEAD(start_date) OVER (PARTITION BY customer_id ORDER BY start_date)` trazem a assinatura seguinte para a mesma linha.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **LAG e LEAD**: [exemplos na referência](../../../docs/referencia-sql.md#lag-e-lead)
- **Métricas de produto**: [exemplos na referência](../../../docs/referencia-sql.md#métricas-de-produto)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
