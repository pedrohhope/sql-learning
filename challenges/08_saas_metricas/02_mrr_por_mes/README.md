# Desafio 02 — MRR mês a mês

O **MRR** (*monthly recurring revenue*) de um mês é a soma do `mrr` das assinaturas
**ativas** naquele mês. Calcule para **todos os 18 meses** da tabela `months`:

| coluna | conteúdo |
|---|---|
| `mes` | `month_start` |
| `clientes_ativos` | clientes distintos com assinatura ativa (`0` se nenhum) |
| `mrr` | soma do `mrr` das assinaturas ativas, `ROUND(..., 2)` (`0` se nenhuma) |

Ordene por `mes`.

**A ordem das linhas importa** neste desafio.

**Tabelas:** `months`, `subscriptions`

**Dica:** Junte o calendário com as assinaturas por **intervalo**, não por igualdade: `LEFT JOIN subscriptions s ON s.start_date <= m.month_start AND (s.end_date IS NULL OR s.end_date > m.month_start)`. Lembre que `end_date` é exclusivo.
