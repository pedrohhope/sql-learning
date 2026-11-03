# Desafio 04 — Reproduções acumuladas em fevereiro

Para cada dia de **fevereiro de 2025**, mostre quantas reproduções houve no dia e o
**total acumulado** do mês até aquele dia:

| coluna | conteúdo |
|---|---|
| `dia` | data no formato `AAAA-MM-DD` |
| `plays_no_dia` | reproduções no dia |
| `plays_acumulados` | soma das reproduções de 01/02 até o dia |

Ordene por `dia`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `plays`

**Dica:** `DATE(played_at)` tira a hora. Total acumulado = `SUM(...) OVER (ORDER BY dia)`. Você pode usar uma agregação dentro da window: `SUM(COUNT(*)) OVER (...)`.

## Para consultar

- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **Datas**: [exemplos na referência](../../../docs/referencia-sql.md#datas-date-strftime-e-julianday)
- **Agregações com OVER**: [exemplos na referência](../../../docs/referencia-sql.md#agregações-com-over)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
