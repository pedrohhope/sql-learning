# Desafio 01 — Receita por região e trimestre

Este módulo usa o banco **`varejo`** (veja `data/varejo/schema.sql`), modelado como um **data warehouse em esquema estrela**: a tabela fato `fact_sales` (uma linha por venda, só chaves e números) e as dimensões `dim_date`, `dim_store` e `dim_product`. A `dim_product` é uma **SCD tipo 2**: quando o preço ou a categoria muda, nasce uma nova linha (nova `product_key`) e a anterior ganha `valid_to`. O `product_id` é o mesmo em todas as versões.

A consulta típica de um esquema estrela: a fato ligada às dimensões para agrupar.

| coluna | conteúdo |
|---|---|
| `regiao` | `dim_store.region` |
| `trimestre` | `dim_date.quarter` |
| `vendas` | número de linhas da fato |
| `receita` | soma de `total_amount`, com `ROUND(..., 2)` |

Ordene por `regiao` e `trimestre`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `fact_sales`, `dim_date`, `dim_store`

**Dica:** Na fato só há chaves: `JOIN dim_date ON date_key` e `JOIN dim_store ON store_key`. Os atributos para agrupar ficam nas dimensões.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **Esquema estrela e SCD tipo 2**: [exemplos na referência](../../../docs/referencia-sql.md#esquema-estrela-e-scd-tipo-2)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
