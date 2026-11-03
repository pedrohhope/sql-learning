# Desafio 01 — Boletim do 1º bimestre da turma 1A

Este módulo usa o banco **`escola`** (veja `data/escola/schema.sql`).

Liste as notas do **1º bimestre** (`term = 1`) dos alunos da turma **`1A`**:

| coluna | conteúdo |
|---|---|
| `aluno` | nome do aluno |
| `disciplina` | nome da disciplina |
| `professor` | nome do professor da disciplina |
| `nota` | a nota (`score`) |

Ordene por `aluno` e depois por `disciplina`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `classes` (turmas), `students` (alunos), `enrollments` (matrículas), `courses` (disciplinas), `teachers` (professores), `grades` (notas)

**Dica:** O caminho é turma → aluno → matrícula → disciplina → professor, e matrícula → nota. São 6 tabelas no mesmo `FROM`.

## Para consultar

- **INNER JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#inner-join)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
