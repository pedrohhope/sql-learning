# Desafio 01 — Faturamento por categoria

Considerando **apenas pedidos com status `pago`**, mostre para cada categoria:

| coluna | conteúdo |
|---|---|
| `categoria` | nome da categoria |
| `qtd_pedidos` | quantos pedidos **diferentes** tiveram produtos da categoria |
| `itens_vendidos` | soma das quantidades vendidas |
| `faturamento` | soma de `quantity * unit_price`, arredondada com `ROUND(..., 2)` |

Categorias sem nenhuma venda paga **não** aparecem.
Ordene do maior para o menor `faturamento`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `categories`, `products`, `order_items`, `orders`

**Dica:** São 4 tabelas encadeadas com `INNER JOIN`. Um pedido com 2 produtos da mesma categoria aparece 2 vezes depois do JOIN — por isso `COUNT(DISTINCT ...)`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
