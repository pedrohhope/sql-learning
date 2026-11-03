# Desafio 04 — Histórico de preços (SCD tipo 2)

Liste os produtos que têm **mais de uma versão** na `dim_product`:

| coluna | conteúdo |
|---|---|
| `product_id` | chave natural |
| `produto` | nome |
| `versoes` | número de linhas do produto na dimensão |
| `primeiro_preco` | preço da versão mais antiga (menor `valid_from`) |
| `preco_atual` | preço da versão com `is_current = 1` |
| `variacao_pct` | `100.0 * (atual - primeiro) / primeiro`, `ROUND(..., 2)` |

Ordene por `product_id`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `dim_product`

**Dica:** Junte a dimensão com ela mesma: uma cópia filtrada em `is_current = 1` e outra na versão de menor `valid_from` (`valid_from = '2025-01-01'` não é garantido — use `MIN`).

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **HAVING**: [exemplos na referência](../../../docs/referencia-sql.md#having)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **Esquema estrela e SCD tipo 2**: [exemplos na referência](../../../docs/referencia-sql.md#esquema-estrela-e-scd-tipo-2)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
