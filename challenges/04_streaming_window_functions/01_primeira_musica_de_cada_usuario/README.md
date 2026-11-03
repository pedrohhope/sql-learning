# Desafio 01 — Primeira música de cada usuário

Este módulo usa o banco **`streaming`** (veja `data/streaming/schema.sql`): usuários, artistas, faixas e cada reprodução (`plays`). O assunto são **window functions** — funções que calculam algo "olhando" outras linhas sem agrupar o resultado (`OVER (...)`).

Descubra a **primeira reprodução** de cada usuário (a de `played_at` mais antigo;
em caso de empate, a de menor `plays.id`):

| coluna | conteúdo |
|---|---|
| `usuario` | nome do usuário |
| `faixa` | título da faixa |
| `artista` | nome do artista |
| `played_at` | data/hora da reprodução |

Ordene por `usuario`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `users`, `plays`, `tracks`, `artists`

**Dica:** `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` numera as linhas dentro de cada grupo. Calcule numa subquery/CTE e filtre `= 1` por fora — não dá para usar window function no `WHERE`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **ROW_NUMBER, RANK e DENSE_RANK**: [exemplos na referência](../../../docs/referencia-sql.md#row_number-rank-e-dense_rank)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
