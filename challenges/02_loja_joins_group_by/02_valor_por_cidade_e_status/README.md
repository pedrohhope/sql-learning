# Desafio 02 — Matriz cidade × status do pedido

Monte uma **matriz** (tabela pivô) com uma linha por cidade de cliente que tenha
feito pelo menos um pedido, e uma coluna de valor para cada status:

| coluna | conteúdo |
|---|---|
| `cidade` | cidade do cliente |
| `valor_pago` | soma de `quantity * unit_price` dos pedidos `pago` |
| `valor_pendente` | idem para `pendente` |
| `valor_cancelado` | idem para `cancelado` |
| `valor_total` | soma de todos os status |

Quando a cidade não tem valor em um status, a célula deve ser `0` (não `NULL`).
Arredonde todas as colunas de valor com `ROUND(..., 2)`. Ordene por `cidade`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `customers`, `orders`, `order_items`

**Dica:** Transformar linhas em colunas = agregação condicional: `SUM(CASE WHEN status = 'pago' THEN ... ELSE 0 END)`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
