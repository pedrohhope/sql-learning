# Desafio 01 — Perfil de nulos

Este módulo usa o banco **`logistica`** (veja `data/logistica/schema.sql`): clientes, pedidos e entregas vindos de sistemas diferentes, **sem limpeza nenhuma**. Há e-mails duplicados com maiúsculas e espaços, cidades escritas de vários jeitos, pedidos de clientes que não existem, datas em dois formatos (`AAAA-MM-DD` e `DD/MM/AAAA`)... Antes de qualquer análise, engenharia de dados precisa **encontrar e tratar** isso.

O primeiro passo de qualidade é medir os buracos. Monte **uma única linha** com:

| coluna | conteúdo |
|---|---|
| `pedidos` | total de linhas em `orders` |
| `pedidos_sem_cliente` | pedidos com `customer_id` nulo |
| `pedidos_sem_total` | pedidos com `total` nulo |
| `entregas` | total de linhas em `deliveries` |
| `entregas_sem_data_entrega` | entregas com `delivered_at` nulo |
| `clientes_sem_email` | clientes com `email` nulo |

**Tabelas:** `orders`, `deliveries`, `customers`

**Dica:** `COUNT(*)` conta linhas; `COUNT(coluna)` conta só os não nulos — a diferença são os nulos. Para juntar várias tabelas numa linha, use subqueries escalares: `SELECT (SELECT ...) AS a, (SELECT ...) AS b`.

## Para consultar

- **Subqueries e EXISTS**: [exemplos na referência](../../../docs/referencia-sql.md#subqueries-e-exists)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
