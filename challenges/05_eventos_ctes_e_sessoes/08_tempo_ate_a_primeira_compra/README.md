# Desafio 08 — Tempo até a primeira compra

Para os usuários que **compraram** pelo menos uma vez, calcule quanto tempo passou do
**primeiro evento** dele no app até a **primeira compra** (`purchase`):

| coluna | conteúdo |
|---|---|
| `usuario` | nome |
| `primeiro_evento` | `event_time` do primeiro evento |
| `primeira_compra` | `event_time` do primeiro `purchase` |
| `horas_ate_comprar` | `(STRFTIME('%s', primeira_compra) - STRFTIME('%s', primeiro_evento)) / 3600.0`, com `ROUND(..., 2)` |

Ordene por `horas_ate_comprar` (menor primeiro) e depois `usuario`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `events`, `app_users`

**Dica:** Uma CTE com `MIN(event_time)` geral e `MIN(CASE WHEN event_type = 'purchase' THEN event_time END)` por usuário resolve. Quem nunca comprou fica com `NULL` — filtre.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **Datas**: [exemplos na referência](../../../docs/referencia-sql.md#datas-date-strftime-e-julianday)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
