# Desafio 08 — Relatório de qualidade de dados

Monte o relatório que um pipeline geraria a cada carga: **uma linha por regra** com a
quantidade de registros que violam a regra.

| `regra` | o que contar |
|---|---|
| `cliente_sem_email` | clientes com `email` nulo |
| `cliente_email_duplicado` | cadastros **extras** de e-mails normalizados repetidos (se um e-mail aparece 3 vezes, conta 2) |
| `entrega_antes_do_envio` | entregas com data de entrega **anterior** à de envio (trate os dois formatos de data) |
| `pedido_duplicado` | cópias de pedidos (mesmo cliente, data e total; não conta o original) |
| `pedido_orfao` | pedidos sem cliente ou com cliente inexistente |
| `pedido_sem_entrega` | pedidos sem nenhuma linha em `deliveries` |
| `pedido_total_invalido` | pedidos com `total` nulo **ou** negativo |

Colunas: `regra`, `qtd`. As 7 regras aparecem mesmo que alguma dê `0`. Ordene por `regra`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `customers`, `orders`, `deliveries`

**Dica:** Um `SELECT 'nome_da_regra' AS regra, COUNT(*) AS qtd FROM ... WHERE ...` por regra, todos unidos com `UNION ALL`. Reaproveite a lógica dos desafios anteriores.
