# Desafio 02 — Fim de semana × dia útil por loja (matriz)

Para cada loja, compare a receita em dias úteis e em fins de semana:

| coluna | conteúdo |
|---|---|
| `loja` | `dim_store.name` |
| `receita_dia_util` | receita em dias com `is_weekend = 0`, `ROUND(..., 2)` |
| `receita_fim_de_semana` | receita em dias com `is_weekend = 1`, `ROUND(..., 2)` |
| `pct_fim_de_semana` | `100.0 * fim de semana / receita total da loja`, `ROUND(..., 2)` |

Use os valores **sem arredondar** no percentual. Ordene por `loja`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `fact_sales`, `dim_date`, `dim_store`

**Dica:** Agregação condicional com o atributo da dimensão de datas: `SUM(CASE WHEN d.is_weekend = 1 THEN ... ELSE 0 END)`.
