# Desafio 07 — Dias sem venda por loja

Usando a `dim_date` como calendário (01/01 a 30/06/2025), conte em quantos dias cada
loja **não teve nenhuma venda**:

| coluna | conteúdo |
|---|---|
| `loja` | `dim_store.name` |
| `dias_sem_venda` | dias do calendário sem nenhuma linha na fato para a loja |

Ordene por `dias_sem_venda` (maior primeiro) e depois `loja`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `dim_date`, `dim_store`, `fact_sales`

**Dica:** É para isso que serve uma dimensão de datas completa: `dim_date CROSS JOIN dim_store` gera todos os pares dia × loja; um `LEFT JOIN fact_sales` mostra quais ficaram vazios.

## Para consultar

- **LEFT JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#left-join)
- **CROSS JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#cross-join)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **Esquema estrela e SCD tipo 2**: [exemplos na referência](../../../docs/referencia-sql.md#esquema-estrela-e-scd-tipo-2)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
