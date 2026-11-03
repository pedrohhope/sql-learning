# Desafio 05 — Alunos em recuperação

Um aluno está em recuperação numa disciplina quando a **média das suas notas
naquela disciplina** é menor que `6`. Liste cada par aluno/disciplina nessa situação:

| coluna | conteúdo |
|---|---|
| `aluno` | nome do aluno |
| `turma` | nome da turma |
| `disciplina` | nome da disciplina |
| `media` | média do aluno na disciplina, com `ROUND(..., 2)` |

Compare a média **sem arredondar** com 6. A ordem das linhas não importa.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** Agrupe por aluno **e** disciplina. Condição sobre `AVG(...)` vai no `HAVING`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **HAVING**: [exemplos na referência](../../../docs/referencia-sql.md#having)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
