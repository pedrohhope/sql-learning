# Desafio 12 — Aluno destaque de cada turma

Descubra, em cada turma, o aluno com a **maior média geral** (média de todas
as suas notas, em todas as disciplinas):

| coluna | conteúdo |
|---|---|
| `turma` | nome da turma |
| `aluno` | nome do aluno destaque |
| `media_geral` | média geral dele, com `ROUND(..., 2)` |

Uma linha por turma, ordenado por `turma`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** Calcule a média por aluno numa subquery, calcule o máximo por turma em outra, e junte as duas com `INNER JOIN` usando turma **e** média como condição.
