# Desafio 07 — Participação de cada faixa no seu gênero

Mostre quanto cada faixa representa das reproduções do seu gênero:

| coluna | conteúdo |
|---|---|
| `genero` | gênero do artista |
| `faixa` | título da faixa |
| `reproducoes` | plays da faixa |
| `pct_do_genero` | `100.0 * plays da faixa / plays do gênero`, com `ROUND(..., 2)` |

Ordene por `genero`, depois `reproducoes` (maior primeiro) e depois `faixa`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `plays`, `tracks`, `artists`

**Dica:** O total do gênero sem perder as linhas das faixas: `SUM(COUNT(*)) OVER (PARTITION BY genre)`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **Agregações com OVER**: [exemplos na referência](../../../docs/referencia-sql.md#agregações-com-over)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
