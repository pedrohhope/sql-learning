# Desafio 04 — Churn mensal de clientes

Um cliente está **ativo** num mês se tem qualquer assinatura ativa nele. Ele deu
**churn** no mês M se estava ativo no mês anterior a M e **não está ativo em M** (trocar de plano
no mesmo mês **não** é churn, porque ele continua ativo).

Para cada mês de **fev/2024 a jun/2025**:

| coluna | conteúdo |
|---|---|
| `mes` | `month_start` |
| `ativos_mes_anterior` | clientes ativos no mês anterior |
| `churn` | desses, quantos não estão ativos no mês |
| `churn_pct` | `100.0 * churn / ativos_mes_anterior`, `ROUND(..., 2)` (`NULL` se não havia ativos) |

Ordene por `mes`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `months`, `subscriptions`

**Dica:** Monte uma CTE `ativos(customer_id, mes)` com os pares distintos cliente × mês ativo. Depois, para cada mês, junte os ativos de `DATE(mes, '-1 month')` com um `LEFT JOIN` nos ativos do mês atual.
