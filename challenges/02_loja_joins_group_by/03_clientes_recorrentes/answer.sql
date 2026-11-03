-- escreva sua query aqui
SELECT 
    c.name AS cliente,
    COUNT(DISTINCT o.id) AS qtd_pedidos,
    COUNT(DISTINCT p.category_id) AS qtd_categorias,    
    ROUND(SUM(oi.quantity * oi.unit_price),2) AS total_gasto,
    ROUND(SUM(oi.quantity * oi.unit_price) / COUNT(DISTINCT o.id),2) AS ticket_medio
FROM customers c

INNER JOIN orders o
    ON o.customer_id = c.id
INNER JOIN order_items oi
    ON oi.order_id = o.id
INNER JOIN products p
    ON p.id = oi.product_id

WHERE o.status != 'cancelado'
GROUP BY c.name
HAVING qtd_pedidos >= 2
ORDER BY total_gasto DESC
