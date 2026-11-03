# Desafio 09 — Mesmo artista em sequência

Conte, para cada usuário, quantas vezes ele tocou uma faixa **do mesmo artista da
reprodução imediatamente anterior dele** (ordem por `played_at` e depois `plays.id`):

| coluna | conteúdo |
|---|---|
| `usuario` | nome |
| `repeticoes` | número de plays em que o artista anterior do mesmo usuário era o mesmo (`0` se nunca) |

A ordem das linhas não importa.

**Tabelas:** `users`, `plays`, `tracks`, `artists`

**Dica:** `LAG(artist_id) OVER (PARTITION BY user_id ORDER BY played_at, id)` traz o artista anterior. Depois some `CASE WHEN atual = anterior THEN 1 ELSE 0 END` por usuário.
