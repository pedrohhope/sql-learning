-- escreva sua query aqui
SELECT
    c.name AS categoria,
    COUNT(DISTINCT o.id) AS qtd_pedidos,
    SUM(oi.quantity) AS itens_vendidos,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS faturamento
FROM categories AS c
INNER JOIN products AS p
    ON p.category_id = c.id
INNER JOIN order_items AS oi
    ON oi.product_id = p.id
INNER JOIN orders AS o
    ON o.id = oi.order_id
WHERE o.status = 'pago'
GROUP BY c.id, c.name
ORDER BY faturamento DESC;
