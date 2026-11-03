# Desafio 05 — Sessões por usuário (sessionização)

Eventos do mesmo usuário fazem parte da mesma **sessão** enquanto o intervalo para o
evento anterior dele for de **até 30 minutos**. Um intervalo **maior que 30 minutos** (ou o
primeiro evento do usuário) começa uma sessão nova.

| coluna | conteúdo |
|---|---|
| `usuario` | nome |
| `qtd_sessoes` | número de sessões |
| `duracao_media_min` | média da duração das sessões (último evento − primeiro evento), em minutos, `ROUND(..., 2)` |

Calcule a duração em minutos com `(STRFTIME('%s', fim) - STRFTIME('%s', inicio)) / 60.0`. Ordene por `usuario`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `events`, `app_users`

**Dica:** É o clássico de 3 passos: (1) `LAG(event_time)` por usuário; (2) marque `1` quando começa sessão nova e faça a soma acumulada desse `1` — isso vira o número da sessão; (3) agrupe por usuário + sessão.

## Para consultar

- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **Datas**: [exemplos na referência](../../../docs/referencia-sql.md#datas-date-strftime-e-julianday)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **Agregações com OVER**: [exemplos na referência](../../../docs/referencia-sql.md#agregações-com-over)
- **LAG e LEAD**: [exemplos na referência](../../../docs/referencia-sql.md#lag-e-lead)
- **Sessionização**: [exemplos na referência](../../../docs/referencia-sql.md#sessionização)

Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
