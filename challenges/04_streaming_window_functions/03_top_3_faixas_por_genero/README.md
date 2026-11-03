# Desafio 03 — Top 3 faixas de cada gênero

Para cada gênero, liste as **3 faixas mais tocadas** (número de reproduções).
Empates na quantidade são desempatados pelo título da faixa (ordem alfabética).

| coluna | conteúdo |
|---|---|
| `genero` | gênero do artista |
| `posicao` | 1, 2 ou 3 |
| `faixa` | título da faixa |
| `artista` | nome do artista |
| `reproducoes` | número de plays da faixa |

Ordene por `genero` e `posicao`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `plays`, `tracks`, `artists`

**Dica:** Primeiro conte os plays por faixa (GROUP BY), depois numere dentro de cada gênero com `ROW_NUMBER() OVER (PARTITION BY genero ORDER BY reproducoes DESC, faixa)` e filtre `<= 3`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **ROW_NUMBER, RANK e DENSE_RANK**: [exemplos na referência](../../../docs/referencia-sql.md#row_number-rank-e-dense_rank)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
