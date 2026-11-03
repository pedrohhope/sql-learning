# Desafio 02 — E-mails duplicados

O mesmo cliente foi cadastrado mais de uma vez, às vezes com o e-mail em maiúsculas ou
com espaços sobrando. Considere o e-mail **normalizado** = sem espaços nas pontas e em minúsculas.
Liste os e-mails normalizados que aparecem **mais de uma vez** (ignore e-mails nulos):

| coluna | conteúdo |
|---|---|
| `email_normalizado` | e-mail tratado |
| `cadastros` | quantas linhas de `customers` têm esse e-mail |
| `primeiro_id` | menor `id` entre elas |
| `ultimo_id` | maior `id` entre elas |

Ordene por `email_normalizado`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `customers`

**Dica:** `LOWER(TRIM(email))` normaliza. Agrupe pela expressão e filtre com `HAVING COUNT(*) > 1`.

## Para consultar

- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **HAVING**: [exemplos na referência](../../../docs/referencia-sql.md#having)
- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **Funções de texto**: [exemplos na referência](../../../docs/referencia-sql.md#texto-trim-lower-upper-e-substr)
- **Deduplicação**: [exemplos na referência](../../../docs/referencia-sql.md#deduplicação)

Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
