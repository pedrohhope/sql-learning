# Desafio 03 — Resumo por professor

Para cada professor que tenha **pelo menos um aluno matriculado** em alguma
das suas disciplinas, mostre:

| coluna | conteúdo |
|---|---|
| `professor` | nome do professor |
| `departamento` | departamento do professor |
| `qtd_disciplinas` | quantas disciplinas dele têm alunos |
| `qtd_alunos` | quantos alunos **diferentes** ele atende |
| `total_matriculas` | total de matrículas nas disciplinas dele |

A ordem das linhas não importa.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** Um aluno pode estar em duas disciplinas do mesmo professor: ele conta 1 vez em `qtd_alunos` e 2 vezes em `total_matriculas`. Não precisa da tabela `grades` aqui.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
