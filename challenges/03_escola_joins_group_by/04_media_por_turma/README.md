# Desafio 04 — Ranking das turmas

Mostre o desempenho de cada turma:

| coluna | conteúdo |
|---|---|
| `turma` | nome da turma |
| `turno` | turno da turma (`shift`) |
| `qtd_alunos` | alunos **diferentes** da turma com alguma nota |
| `media_geral` | média de todas as notas da turma, com `ROUND(..., 2)` |

Ordene da maior para a menor `media_geral`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** Alunos sem matrícula não têm nota — o `INNER JOIN` já os deixa de fora.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
