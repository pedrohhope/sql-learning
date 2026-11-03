# Desafio 07 — Maior sequência de dias ativos (gaps and islands)

Para cada usuário, encontre a **maior sequência de dias consecutivos** em que ele teve
pelo menos um evento. Se houver empate entre sequências do mesmo usuário, fique com a que
começou primeiro.

| coluna | conteúdo |
|---|---|
| `usuario` | nome |
| `maior_sequencia` | número de dias da maior sequência |
| `inicio` | primeiro dia da sequência (`AAAA-MM-DD`) |
| `fim` | último dia da sequência |

Ordene por `usuario`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `events`, `app_users`

**Dica:** Truque clássico: pegue os dias distintos de cada usuário e numere com `ROW_NUMBER`. Em dias consecutivos, `JULIANDAY(dia) - ROW_NUMBER()` é constante — esse valor identifica a "ilha".
