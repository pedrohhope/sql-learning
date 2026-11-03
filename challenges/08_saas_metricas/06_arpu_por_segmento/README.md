# Desafio 06 — ARPU por segmento em junho/2025

O **ARPU** (*average revenue per user*) é o MRR dividido pelo número de clientes ativos.
Calcule para o mês **2025-06-01**, por segmento do cliente:

| coluna | conteúdo |
|---|---|
| `segmento` | `customers.segment` |
| `clientes_ativos` | clientes distintos com assinatura ativa em 2025-06-01 |
| `mrr` | soma do `mrr` dessas assinaturas, `ROUND(..., 2)` |
| `arpu` | `mrr / clientes_ativos`, `ROUND(..., 2)` |

Ordene por `arpu` (maior primeiro).

**A ordem das linhas importa** neste desafio.

**Tabelas:** `subscriptions`, `customers`

**Dica:** Filtre as assinaturas ativas na data com a regra de sempre e agrupe pelo atributo do cliente.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **Métricas de produto**: [exemplos na referência](../../../docs/referencia-sql.md#métricas-de-produto)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
