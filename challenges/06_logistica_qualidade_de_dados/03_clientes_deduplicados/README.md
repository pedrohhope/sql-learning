# Desafio 03 — Tabela de clientes deduplicada

Gere a versão **limpa** da tabela de clientes: **uma linha por e-mail normalizado**
(`LOWER(TRIM(email))`), ignorando clientes sem e-mail. Entre os cadastros repetidos, fique
com o **mais antigo** (menor `created_at`; empate → menor `id`).

| coluna | conteúdo |
|---|---|
| `id` | id do cadastro escolhido |
| `nome` | `name` sem espaços nas pontas |
| `email` | e-mail normalizado |
| `created_at` | data de cadastro do escolhido |

Ordene por `id`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `customers`

**Dica:** `ROW_NUMBER() OVER (PARTITION BY LOWER(TRIM(email)) ORDER BY created_at, id)` e fique com `= 1`. É o padrão de deduplicação mais usado em pipelines.

## Para consultar

- **NULL, COALESCE e NULLIF**: [exemplos na referência](../../../docs/referencia-sql.md#null-coalesce-e-nullif)
- **Funções de texto**: [exemplos na referência](../../../docs/referencia-sql.md#texto-trim-lower-upper-e-substr)
- **WITH (CTE)**: [exemplos na referência](../../../docs/referencia-sql.md#with-cte)
- **ROW_NUMBER, RANK e DENSE_RANK**: [exemplos na referência](../../../docs/referencia-sql.md#row_number-rank-e-dense_rank)
- **Deduplicação**: [exemplos na referência](../../../docs/referencia-sql.md#deduplicação)

Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
