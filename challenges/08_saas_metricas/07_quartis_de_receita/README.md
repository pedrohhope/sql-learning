# Desafio 07 — Quartis de clientes por receita paga

Divida os clientes em **4 quartis** pela receita **efetivamente paga** (soma de `amount`
dos pagamentos com `status = 'paid'`). Quartil 1 = quem mais pagou; empates desempatados por
`customers.id`. Depois resuma cada quartil:

| coluna | conteúdo |
|---|---|
| `quartil` | 1 a 4 |
| `clientes` | clientes no quartil |
| `receita_min` | menor receita do quartil, `ROUND(..., 2)` |
| `receita_max` | maior receita do quartil, `ROUND(..., 2)` |
| `receita_total` | soma do quartil, `ROUND(..., 2)` |
| `pct_da_receita` | `100.0 * receita do quartil / receita total paga`, `ROUND(..., 2)` |

Ordene por `quartil`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `payments`

**Dica:** Três passos: receita por cliente → `NTILE(4) OVER (ORDER BY receita DESC, customer_id)` → agrupar por quartil. O `pct_da_receita` mostra a concentração (o famoso 80/20).
