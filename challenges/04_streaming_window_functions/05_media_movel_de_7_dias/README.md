# Desafio 05 — Média móvel de 7 dias em março

Calcule, para cada dia de **março de 2025**, os minutos ouvidos no dia e a
**média móvel de 7 dias** (o dia atual e os 6 dias anteriores — todo dia tem reprodução):

| coluna | conteúdo |
|---|---|
| `dia` | data `AAAA-MM-DD` |
| `minutos_no_dia` | `SUM(seconds_played) / 60.0`, com `ROUND(..., 2)` |
| `media_movel_7d` | média dos minutos dos 7 dias, com `ROUND(..., 2)` |

Calcule a média sobre os minutos **sem arredondar**. Atenção: a média de 01/03 usa dias de
fevereiro! Ordene por `dia`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `plays`

**Dica:** `AVG(...) OVER (ORDER BY dia ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)`. Se você filtrar março no mesmo `SELECT` da window, os dias de fevereiro somem antes do cálculo — calcule numa CTE e filtre depois.

## Para consultar

- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **Datas**: [exemplos na referência](../../../docs/referencia-sql.md#datas-date-strftime-e-julianday)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **Agregações com OVER**: [exemplos na referência](../../../docs/referencia-sql.md#agregações-com-over)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
