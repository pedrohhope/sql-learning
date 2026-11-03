# Desafio 05 — Receita por categoria: na época da venda × hoje

Alguns produtos **mudaram de categoria** (ex.: a Garrafa Térmica saiu de Cozinha e foi para
Utilidades). Isso muda o relatório dependendo da versão da dimensão usada:

- **histórica**: categoria da versão ligada à venda (`fact_sales.product_key`);
- **atual**: categoria da versão `is_current = 1` do mesmo `product_id`.

| coluna | conteúdo |
|---|---|
| `categoria` | nome da categoria |
| `receita_historica` | receita pela visão histórica, `ROUND(..., 2)` (`0` se nenhuma) |
| `receita_atual` | receita pela visão atual, `ROUND(..., 2)` (`0` se nenhuma) |

Inclua toda categoria que aparece em pelo menos uma das visões. Ordene por `categoria`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `fact_sales`, `dim_product`

**Dica:** Calcule cada visão numa CTE. Para a atual: `fact → dim_product (versão da venda) → dim_product atual` via `product_id` + `is_current = 1`. Depois junte as duas por categoria (comece da lista de categorias das duas visões com `UNION`).

## Para consultar

- **LEFT JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#left-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **UNION ALL**: [exemplos na referência](../../../docs/referencia-sql.md#union-all)
- **Esquema estrela e SCD tipo 2**: [exemplos na referência](../../../docs/referencia-sql.md#esquema-estrela-e-scd-tipo-2)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
