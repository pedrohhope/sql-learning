# Desafio 09 — Grade completa turma × disciplina (com zeros)

A coordenação quer ver **todas** as combinações de turma e disciplina — inclusive
as que não têm ninguém matriculado — com a quantidade de matrículas:

| coluna | conteúdo |
|---|---|
| `turma` | nome da turma |
| `disciplina` | nome da disciplina |
| `qtd_matriculas` | matrículas de alunos da turma na disciplina (`0` se nenhuma) |

São 4 turmas × 8 disciplinas = **32 linhas**. Ordene por `turma` e depois `disciplina`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `classes`, `courses`, `students`, `enrollments`

**Dica:** `CROSS JOIN` gera todas as combinações. Depois, as matrículas entram com `LEFT JOIN` (um `INNER JOIN` aqui apagaria as combinações vazias). `COUNT(coluna)` não conta `NULL`.

## Para consultar

- **LEFT JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#left-join)
- **CROSS JOIN**: [exemplos na referência](../../../docs/referencia-sql.md#cross-join)
- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
