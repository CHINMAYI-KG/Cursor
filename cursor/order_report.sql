SELECT
    o.order_id,
    o.order_date,
    c.first_name || ' ' || c.last_name AS customer_name,
    p.name AS product_name,
    oi.quantity,
    oi.unit_price AS price,
    oi.quantity * oi.unit_price AS total_amount_for_item,
    pay.status AS payment_status
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
JOIN order_items AS oi ON oi.order_id = o.order_id
JOIN products AS p ON p.product_id = oi.product_id
LEFT JOIN payments AS pay ON pay.order_id = o.order_id
ORDER BY o.order_date DESC, o.order_id, p.name;

