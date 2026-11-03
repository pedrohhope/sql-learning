# Desafio 01 — Usuários ativos por dia (DAU)

Este módulo usa o banco **`eventos`** (veja `data/eventos/schema.sql`): o log de eventos de um app de compras, do jeito que chega num data lake — uma linha por clique. O funil do app é `app_open` → `view_product` → `add_to_cart` → `checkout` → `purchase`. O assunto são **CTEs** (`WITH ...`): quebrar uma análise grande em passos com nome.

Calcule o **DAU** (*daily active users*): quantos usuários **distintos** tiveram pelo
menos um evento em cada dia.

| coluna | conteúdo |
|---|---|
| `dia` | data `AAAA-MM-DD` |
| `usuarios_ativos` | usuários distintos com evento no dia |

Mostre só os dias que têm eventos. Ordene por `dia`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `events`

**Dica:** `DATE(event_time)` e `COUNT(DISTINCT user_id)`. Um usuário com 30 eventos no dia conta 1.

## Para consultar

- **GROUP BY e agregações**: [exemplos na referência](../../../docs/referencia-sql.md#group-by-count-sum-e-avg)
- **Datas**: [exemplos na referência](../../../docs/referencia-sql.md#datas-date-strftime-e-julianday)
Índice completo de exemplos: [docs/referencia-sql.md](../../../docs/referencia-sql.md)
