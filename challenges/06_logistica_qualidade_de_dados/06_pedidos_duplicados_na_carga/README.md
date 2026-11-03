# Desafio 06 — Pedidos duplicados na carga

Uma carga rodou duas vezes e alguns pedidos entraram repetidos (mesmo `customer_id`,
mesma `order_date` e mesmo `total`, só com `id` diferente). Para cada cópia, mostre qual
pedido ela duplica — o **original** é o de menor `id` do grupo:

| coluna | conteúdo |
|---|---|
| `id_duplicado` | id da cópia |
| `id_original` | menor id do grupo |

Só as cópias aparecem (o original não). Ordene por `id_duplicado`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `orders`

**Dica:** `ROW_NUMBER() OVER (PARTITION BY customer_id, order_date, total ORDER BY id)` — as linhas com número maior que 1 são cópias. `MIN(id) OVER (PARTITION BY ...)` dá o original.

## Para consultar

- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **ROW_NUMBER, RANK e DENSE_RANK**: [exemplos na referência](../../../docs/referencia-sql.md#row_number-rank-e-dense_rank)
- **Agregações com OVER**: [exemplos na referência](../../../docs/referencia-sql.md#agregações-com-over)
- **Deduplicação**: [exemplos na referência](../../../docs/referencia-sql.md#deduplicação)

Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
