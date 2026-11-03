# Desafio 08 — Quartis de usuários por tempo ouvido

Divida os usuários em **4 quartis** pelo total de minutos ouvidos (quartil 1 = os que
mais ouvem). Empates no total são desempatados pelo nome do usuário.

| coluna | conteúdo |
|---|---|
| `usuario` | nome |
| `minutos_totais` | `SUM(seconds_played) / 60.0`, com `ROUND(..., 2)` |
| `quartil` | 1 a 4 |

Ordene por `quartil` e depois `minutos_totais` (maior primeiro).

**A ordem das linhas importa** neste desafio.

**Tabelas:** `plays`, `users`

**Dica:** `NTILE(4) OVER (ORDER BY ...)` reparte as linhas ordenadas em 4 baldes do mesmo tamanho.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **NTILE**: [exemplos na referência](../../../docs/referencia-sql.md#ntile)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
