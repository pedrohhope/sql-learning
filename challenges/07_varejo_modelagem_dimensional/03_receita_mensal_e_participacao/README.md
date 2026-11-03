# Desafio 03 — Receita mensal e participação no semestre

Mostre a receita de cada mês e quanto ela representa do semestre inteiro:

| coluna | conteúdo |
|---|---|
| `mes` | número do mês (`dim_date.month`) |
| `nome_mes` | `dim_date.month_name` |
| `receita` | `ROUND(SUM(total_amount), 2)` |
| `pct_do_semestre` | `100.0 * receita do mês / receita total`, `ROUND(..., 2)` |

Ordene por `mes`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `fact_sales`, `dim_date`

**Dica:** O total do semestre sem subquery: `SUM(SUM(f.total_amount)) OVER ()` — a window sem `PARTITION` olha todas as linhas do resultado agrupado.
