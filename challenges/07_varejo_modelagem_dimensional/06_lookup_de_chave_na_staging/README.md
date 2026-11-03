# Desafio 06 — Lookup da chave substituta na staging

As vendas da `stg_sales` chegaram só com o `product_id`. Para carregá-las na fato é
preciso descobrir a **`product_key` da versão vigente na data da venda**
(`valid_from <= sale_date <= valid_to`, os dois limites inclusivos):

| coluna | conteúdo |
|---|---|
| `staging_id` | id da staging |
| `sale_date` | data da venda |
| `product_id` | chave natural |
| `product_key` | chave da versão vigente |
| `preco_vigente` | `price` dessa versão |
| `total` | `quantity * preco_vigente`, `ROUND(..., 2)` |

Ordene por `staging_id`. Atenção às vendas que caem exatamente no dia de uma troca de preço!

**A ordem das linhas importa** neste desafio.

**Tabelas:** `stg_sales`, `dim_product`

**Dica:** `JOIN dim_product p ON p.product_id = s.product_id AND s.sale_date BETWEEN p.valid_from AND p.valid_to`. Usar `is_current = 1` aqui é o erro clássico — aplicaria o preço de hoje a vendas antigas.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **Esquema estrela e SCD tipo 2**: [exemplos na referência](../../../docs/referencia-sql.md#esquema-estrela-e-scd-tipo-2)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
