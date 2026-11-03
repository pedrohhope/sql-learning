# Desafio 02 — Média por disciplina

Para cada disciplina que tenha notas lançadas, mostre:

| coluna | conteúdo |
|---|---|
| `disciplina` | nome da disciplina |
| `professor` | nome do professor |
| `qtd_alunos` | quantos alunos **diferentes** têm nota na disciplina |
| `media` | média de todas as notas, com `ROUND(..., 2)` |

A ordem das linhas não importa.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** Cada aluno tem várias notas por disciplina (uma por bimestre). `COUNT(*)` conta notas, não alunos.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
