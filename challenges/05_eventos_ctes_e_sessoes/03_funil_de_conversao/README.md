# Desafio 03 — Funil de conversão

Monte o funil: para cada etapa, quantos usuários **distintos** chegaram a ter
aquele evento pelo menos uma vez, e o percentual em relação ao topo do funil (`app_open`):

| coluna | conteúdo |
|---|---|
| `ordem` | 1 = `app_open`, 2 = `view_product`, 3 = `add_to_cart`, 4 = `checkout`, 5 = `purchase` |
| `etapa` | nome do evento |
| `usuarios` | usuários distintos com esse evento |
| `pct_do_topo` | `100.0 * usuarios / usuarios em app_open`, com `ROUND(..., 2)` |

Ordene por `ordem`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `events`

**Dica:** Uma CTE com `CASE event_type WHEN 'app_open' THEN 1 ...` dá a ordem. O total do topo pode vir de uma subquery escalar ou de `MAX(usuarios) OVER ()`.

## Para consultar

- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **Subqueries e EXISTS**: [exemplos na referência](../../../docs/referencia-sql.md#subqueries-e-exists)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
