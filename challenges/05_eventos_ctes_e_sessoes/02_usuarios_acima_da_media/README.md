# Desafio 02 — Usuários acima da média de eventos

Liste os usuários cujo total de eventos é **maior que a média de eventos por usuário**:

| coluna | conteúdo |
|---|---|
| `usuario` | nome |
| `plataforma` | `platform` |
| `qtd_eventos` | total de eventos do usuário |
| `media_geral` | média de eventos por usuário, com `ROUND(..., 2)` |

Compare com a média **sem arredondar**. Ordene por `qtd_eventos` (maior primeiro) e `usuario`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `events`, `app_users`

**Dica:** Duas CTEs encadeadas: a 1ª conta eventos por usuário; a 2ª tira a média dessa contagem. Depois junte as duas (`CROSS JOIN` com a CTE de 1 linha funciona).

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **CROSS JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#cross-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
