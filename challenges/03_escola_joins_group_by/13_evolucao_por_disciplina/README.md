# Desafio 13 — Evolução do 1º para o 3º bimestre

Para cada disciplina com notas, compare a média do 1º bimestre com a do 3º:

| coluna | conteúdo |
|---|---|
| `disciplina` | nome da disciplina |
| `media_b1` | média das notas do bimestre 1, com `ROUND(..., 2)` |
| `media_b3` | média das notas do bimestre 3, com `ROUND(..., 2)` |
| `evolucao` | `ROUND(média_b3 - média_b1, 2)` — subtraia as médias **sem arredondar** e só então arredonde |

Ordene da maior para a menor `evolucao`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `courses`, `enrollments`, `grades`

**Dica:** Dá para fazer a subtração direto entre duas agregações condicionais: `AVG(CASE WHEN ... END) - AVG(CASE WHEN ... END)`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
