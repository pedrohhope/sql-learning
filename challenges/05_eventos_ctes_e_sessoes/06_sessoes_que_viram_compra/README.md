# Desafio 06 — Sessões que terminam em compra

Usando a **mesma regra de sessão do desafio "Sessões por usuário"** (intervalo maior
que 30 minutos abre sessão nova), calcule por plataforma:

| coluna | conteúdo |
|---|---|
| `plataforma` | `platform` |
| `sessoes` | número de sessões |
| `sessoes_com_compra` | sessões que têm pelo menos um `purchase` |
| `pct_com_compra` | `100.0 * sessoes_com_compra / sessoes`, com `ROUND(..., 2)` |

Ordene por `plataforma`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `events`, `app_users`

**Dica:** Reaproveite as CTEs de sessionização e, ao agrupar por usuário + sessão, calcule `MAX(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END)` para saber se a sessão teve compra.

## Para consultar

- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **Datas**: [exemplos na referência](../../../docs/referencia-sql.md#datas-date-strftime-e-julianday)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **LAG e LEAD**: [exemplos na referência](../../../docs/referencia-sql.md#lag-e-lead)
- **Sessionização**: [exemplos na referência](../../../docs/referencia-sql.md#sessionização)

Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
