# Desafio 04 — Cidades padronizadas

A coluna `city` tem `"curitiba"`, `" CURITIBA"`, `"Curitiba "`... Padronize para
**primeira letra maiúscula e o resto minúsculo, sem espaços nas pontas** (ex.: `Curitiba`) e
conte os cadastros de cada cidade (ignore cidade nula):

| coluna | conteúdo |
|---|---|
| `cidade` | nome padronizado |
| `cadastros` | linhas de `customers` com essa cidade |

Ordene por `cidade`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `customers`

**Dica:** `UPPER(SUBSTR(TRIM(city), 1, 1)) || LOWER(SUBSTR(TRIM(city), 2))`. Agrupe por essa expressão (pode usar o alias no `GROUP BY` do SQLite).

## Para consultar

- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **Funções de texto**: [exemplos na referência](../../../docs/referencia-sql.md#texto-trim-lower-upper-e-substr)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
