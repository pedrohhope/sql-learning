# Desafio 05 — Pedidos órfãos

Um pedido é **órfão** quando não tem cliente (`customer_id` nulo) ou aponta para um
cliente que **não existe** em `customers`. Liste-os:

| coluna | conteúdo |
|---|---|
| `pedido_id` | `orders.id` |
| `customer_id` | o valor que está no pedido |
| `motivo` | `'sem cliente'` (nulo) ou `'cliente inexistente'` |

Ordene por `pedido_id`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `orders`, `customers`

**Dica:** `LEFT JOIN customers` e filtre onde o lado de `customers` ficou `NULL` — um `INNER JOIN` esconderia justamente esses pedidos.

## Para consultar

- **LEFT JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#left-join)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
