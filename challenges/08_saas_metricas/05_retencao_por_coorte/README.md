# Desafio 05 — Retenção por coorte trimestral (matriz)

A **coorte** de um cliente é o trimestre da sua **primeira** assinatura (menor
`start_date`), no formato `2024-T1`, `2024-T2`... Considere só clientes cuja primeira assinatura
começou em **2024**. Um cliente está retido "após N meses" se está ativo no mês
`DATE(primeiro_start, '+N months')`.

| coluna | conteúdo |
|---|---|
| `coorte` | `AAAA-Tn` |
| `clientes` | clientes na coorte |
| `retidos_3m` | ativos 3 meses após a primeira assinatura |
| `retidos_6m` | ativos 6 meses após |
| `retencao_3m_pct` | `100.0 * retidos_3m / clientes`, `ROUND(..., 2)` |
| `retencao_6m_pct` | `100.0 * retidos_6m / clientes`, `ROUND(..., 2)` |

Ordene por `coorte`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `subscriptions`

**Dica:** Trimestre: `(CAST(STRFTIME('%m', d) AS INTEGER) + 2) / 3`. Para cada cliente calcule (CTE) a primeira data; "ativo em X" vira um `EXISTS (SELECT 1 FROM subscriptions WHERE ... start_date <= X AND (end_date IS NULL OR end_date > X))`.

## Para consultar

- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **Datas**: [exemplos na referência](../../../docs/referencia-sql.md#datas-date-strftime-e-julianday)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **Subqueries e EXISTS**: [exemplos na referência](../../../docs/referencia-sql.md#subqueries-e-exists)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **Métricas de produto**: [exemplos na referência](../../../docs/referencia-sql.md#métricas-de-produto)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
