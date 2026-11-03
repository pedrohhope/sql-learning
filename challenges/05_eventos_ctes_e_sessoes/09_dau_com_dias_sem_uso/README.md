# Desafio 09 — DAU completo, com os dias sem uso

Houve um dia em que o app ficou fora do ar e ninguém usou. O relatório de DAU precisa
mostrar **todos os dias de 01/03/2025 a 21/03/2025**, com `0` nos dias sem evento:

| coluna | conteúdo |
|---|---|
| `dia` | data `AAAA-MM-DD` |
| `usuarios_ativos` | usuários distintos com evento no dia (`0` se nenhum) |

São **21 linhas**. Ordene por `dia`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `events`

**Dica:** Gere o calendário com uma **CTE recursiva**: `WITH RECURSIVE calendario(dia) AS (SELECT '2025-03-01' UNION ALL SELECT DATE(dia, '+1 day') FROM calendario WHERE dia < '2025-03-21')` e faça `LEFT JOIN`.
