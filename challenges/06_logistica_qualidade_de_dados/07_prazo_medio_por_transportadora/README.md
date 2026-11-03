# Desafio 07 — Prazo médio de entrega por transportadora

Calcule o prazo médio (dias entre `shipped_at` e `delivered_at`) por transportadora.
Para isso, trate os dados:

1. **Transportadora** padronizada: sem espaços nas pontas, primeira letra maiúscula e o resto
   minúsculo (`" jadlog"` → `Jadlog`).
2. **Datas**: algumas estão como `DD/MM/AAAA`. Converta para `AAAA-MM-DD` antes de calcular.
3. Ignore entregas sem `delivered_at` e as **impossíveis** (entregue antes de enviar).

| coluna | conteúdo |
|---|---|
| `transportadora` | nome padronizado |
| `entregas_validas` | entregas usadas no cálculo |
| `prazo_medio_dias` | média de `JULIANDAY(entrega) - JULIANDAY(envio)`, com `ROUND(..., 2)` |

Ordene por `transportadora`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `deliveries`

**Dica:** Detecte o formato pela posição da barra: `CASE WHEN SUBSTR(x, 3, 1) = '/' THEN SUBSTR(x, 7, 4) || '-' || SUBSTR(x, 4, 2) || '-' || SUBSTR(x, 1, 2) ELSE x END`. Faça a limpeza numa CTE e o cálculo depois.

## Para consultar

- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **Funções de texto**: [exemplos na referência](../../../docs/referencia-sql.md#texto-trim-lower-upper-e-substr)
- **Datas**: [exemplos na referência](../../../docs/referencia-sql.md#datas-date-strftime-e-julianday)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
