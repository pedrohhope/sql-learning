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
