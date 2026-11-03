-- escreva sua query aqui
SELECT 
    c.city AS CIDADE,
    COALESCE(ROUND(SUM(CASE WHEN o.status = 'pago' THEN oi.quantity * oi.unit_price ELSE 0 END), 2), 0) AS valor_pago,
    COALESCE(ROUND(SUM(CASE WHEN o.status = 'pendente' THEN oi.quantity * oi.unit_price ELSE 0 END), 2), 0) AS valor_pendente,
    COALESCE(ROUND(SUM(CASE WHEN o.status = 'cancelado' THEN oi.quantity * oi.unit_price ELSE 0 END), 2), 0) AS valor_cancelado,
    COALESCE(ROUND(SUM(oi.quantity * oi.unit_price), 2), 0) AS valor_total
    
FROM customers c

INNER JOIN orders o
    ON o.customer_id = c.id
INNER JOIN order_items oi
    ON oi.order_id = o.id

GROUP BY c.city
ORDER BY c.city
