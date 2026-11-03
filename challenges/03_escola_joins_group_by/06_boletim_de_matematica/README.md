# Desafio 06 — Matriz de boletim — Matemática

Monte o boletim de **Matemática** de todos os alunos em formato de matriz:
uma linha por aluno, uma coluna por bimestre.

| coluna | conteúdo |
|---|---|
| `turma` | nome da turma |
| `aluno` | nome do aluno |
| `b1`, `b2`, `b3`, `b4` | nota do bimestre 1, 2, 3 e 4 |
| `media` | média das notas lançadas, com `ROUND(..., 2)` |

As turmas da tarde ainda não têm o 4º bimestre lançado: nesses casos `b4`
deve ficar **`NULL`** (não `0`!). Ordene por `turma` e depois `aluno`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** `MAX(CASE WHEN g.term = 1 THEN g.score END)` pega a nota do bimestre 1. Sem `ELSE`, o `CASE` devolve `NULL` — e `AVG` ignora `NULL`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
