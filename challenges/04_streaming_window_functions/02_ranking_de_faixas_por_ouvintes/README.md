# Desafio 02 — Ranking de faixas por ouvintes

Monte o ranking das faixas pelo número de **ouvintes distintos** (usuários
diferentes que tocaram a faixa pelo menos uma vez):

| coluna | conteúdo |
|---|---|
| `faixa` | título da faixa |
| `artista` | nome do artista |
| `ouvintes` | número de usuários distintos |
| `posicao_rank` | `RANK()` por `ouvintes` (maior primeiro) |
| `posicao_dense_rank` | `DENSE_RANK()` pelo mesmo critério |

Ordene por `posicao_rank` e depois por `faixa`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `plays`, `tracks`, `artists`

**Dica:** Compare as duas colunas de posição: em empates, `RANK` pula números (1, 1, 3) e `DENSE_RANK` não (1, 1, 2). Dá para usar `COUNT(DISTINCT ...)` dentro do `ORDER BY` do `OVER`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **ROW_NUMBER, RANK e DENSE_RANK**: [exemplos na referência](../../../docs/referencia-sql.md#row_number-rank-e-dense_rank)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
