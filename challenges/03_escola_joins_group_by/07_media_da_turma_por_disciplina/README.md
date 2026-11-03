# Desafio 07 — Matriz turma × disciplina

Monte uma matriz com uma linha por turma e uma coluna por disciplina, com a
**média das notas** da turma naquela disciplina (`ROUND(..., 2)`):

`turma`, `matematica`, `fisica`, `portugues`, `ingles`, `historia`, `geografia`, `quimica`

Nem toda turma tem todas as disciplinas (o 1º ano não tem Química, o 2º ano não
tem Geografia): essas células devem ficar `NULL`. Ordene por `turma`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** Mesma ideia da matriz de boletim, mas usando `AVG(CASE WHEN co.name = '...' THEN g.score END)`.
