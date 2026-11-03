# Desafio 03 — Clientes recorrentes e ticket médio

Ignorando pedidos `cancelado`, mostre os clientes com **2 ou mais pedidos**:

| coluna | conteúdo |
|---|---|
| `cliente` | nome do cliente |
| `qtd_pedidos` | número de pedidos (não de itens!) |
| `qtd_categorias` | número de categorias distintas compradas |
| `total_gasto` | soma de `quantity * unit_price`, com `ROUND(..., 2)` |
| `ticket_medio` | total gasto dividido pelo número de pedidos, com `ROUND(..., 2)` |

Ordene do maior para o menor `total_gasto`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `customers`, `orders`, `order_items`, `products`

**Dica:** Depois do JOIN com `order_items`, cada pedido vira uma linha **por item**: `COUNT(*)` conta itens. Filtro de linha vai no `WHERE`; filtro sobre agregação vai no `HAVING`.
