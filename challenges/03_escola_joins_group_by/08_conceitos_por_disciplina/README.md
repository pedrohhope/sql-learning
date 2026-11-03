# Desafio 08 — Distribuição de conceitos por disciplina

Cada nota vira um conceito:

| conceito | regra |
|---|---|
| A | nota `>= 9` |
| B | nota `>= 7` e `< 9` |
| C | nota `>= 5` e `< 7` |
| D | nota `< 5` |

Para cada disciplina com notas, conte quantas notas caíram em cada conceito:

`disciplina`, `conceito_a`, `conceito_b`, `conceito_c`, `conceito_d`, `total_notas`

Ordene por `disciplina`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `courses`, `enrollments`, `grades`

**Dica:** `SUM(CASE WHEN condição THEN 1 ELSE 0 END)` é o jeito clássico de contar com filtro.
