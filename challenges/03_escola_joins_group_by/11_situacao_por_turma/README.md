# Desafio 11 — Matriz de situação por turma

Usando **as mesmas regras de situação do desafio "Situação do aluno"** (calculadas por
aluno + disciplina), monte uma matriz com uma linha por turma:

`turma`, `aprovado`, `recuperacao`, `reprovado`, `reprovado_por_falta`, `total`

Cada célula conta quantos pares aluno/disciplina da turma estão naquela situação
(`0` quando nenhum). `total` é a soma das quatro. Ordene por `turma`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** São **dois níveis** de agregação: primeiro agrupe por aluno + disciplina para descobrir a situação (subquery no `FROM` ou `WITH`), depois agrupe esse resultado por turma.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
