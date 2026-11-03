# Desafio 10 — Situação final de cada aluno por disciplina

Calcule a situação de cada aluno em cada disciplina em que tem notas:

| coluna | conteúdo |
|---|---|
| `aluno` | nome do aluno |
| `turma` | nome da turma |
| `disciplina` | nome da disciplina |
| `media` | média das notas, com `ROUND(..., 2)` |
| `total_faltas` | soma de `absences` |
| `situacao` | texto conforme as regras abaixo |

Regras, **nessa ordem de prioridade** (use a média sem arredondar):

1. `total_faltas > 12` → `'reprovado por falta'`
2. média `>= 6` → `'aprovado'`
3. média `>= 4` → `'recuperacao'`
4. caso contrário → `'reprovado'`

A ordem das linhas não importa.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** Dá para usar agregações dentro de um `CASE`: `CASE WHEN SUM(g.absences) > 12 THEN ...`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
