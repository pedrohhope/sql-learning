# Desafio 08 — Distribuição de conceitos por disciplina

Cada nota vira um conceito:

| conceito | regra |
|---|---|
| A | nota `>= 9` |
| B | nota `>= 7` e `< 9` |
| C | nota `>= 5` e `< 7` |
| D | nota `< 5` |

Para cada disciplina com notas, conte quantas notas caíram em cada conceito:

`disciplina`, `conceito_a`, `conceito_b`, `conceito_c`, `conceito_d`, `total_notas`

Ordene por `disciplina`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `courses`, `enrollments`, `grades`

**Dica:** `SUM(CASE WHEN condição THEN 1 ELSE 0 END)` é o jeito clássico de contar com filtro.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
