# Desafio 01 — Novos clientes por mês

Este módulo usa o banco **`saas`** (veja `data/saas/schema.sql`): clientes de uma empresa de software por assinatura, as assinaturas (com plano e MRR) e os pagamentos. Leia o comentário do schema: uma assinatura está **ativa no mês M** quando `start_date <= M` e (`end_date IS NULL` ou `end_date > M`). A tabela `months` é o calendário (jan/2024 a jun/2025). Estas são as métricas que times de dados calculam todo mês para a diretoria.

Conte quantos clientes se cadastraram (`signup_date`) em cada mês:

| coluna | conteúdo |
|---|---|
| `mes` | `AAAA-MM` |
| `novos_clientes` | clientes com `signup_date` no mês |
| `acumulado` | total de clientes cadastrados até o mês (inclusive) |

Mostre só meses com cadastro. Ordene por `mes`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `customers`

**Dica:** `SUBSTR(signup_date, 1, 7)` dá o mês. O acumulado é `SUM(COUNT(*)) OVER (ORDER BY mes)`.

## Para consultar

- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **Funções de texto**: [exemplos na referência](../../../docs/referencia-sql.md#texto-trim-lower-upper-e-substr)
- **Agregações com OVER**: [exemplos na referência](../../../docs/referencia-sql.md#agregações-com-over)
- **Métricas de produto**: [exemplos na referência](../../../docs/referencia-sql.md#métricas-de-produto)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
