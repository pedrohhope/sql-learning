# Desafio 08 — Falhas de pagamento por mês

Monitore as cobranças que falharam:

| coluna | conteúdo |
|---|---|
| `mes` | `AAAA-MM` de `paid_at` |
| `cobrancas` | total de tentativas de cobrança no mês |
| `falhas` | tentativas com `status = 'failed'` |
| `valor_falhado` | soma do `amount` das falhas, `ROUND(..., 2)` (`0` se nenhuma) |
| `taxa_falha_pct` | `100.0 * falhas / cobrancas`, `ROUND(..., 2)` |

Mostre só meses com cobrança. Ordene por `mes`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `payments`

**Dica:** Tudo numa passada só, com agregação condicional: `SUM(CASE WHEN status = 'failed' THEN ... ELSE 0 END)`.

## Para consultar

- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **CASE WHEN e matrizes**: [exemplos na referência](../../../docs/referencia-sql.md#case-when-e-matrizes)
- **Funções de texto**: [exemplos na referência](../../../docs/referencia-sql.md#texto-trim-lower-upper-e-substr)
- **ROUND e divisão inteira**: [exemplos na referência](../../../docs/referencia-sql.md#round-e-divisão-inteira)
- **Métricas de produto**: [exemplos na referência](../../../docs/referencia-sql.md#métricas-de-produto)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
