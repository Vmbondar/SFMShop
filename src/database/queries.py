# Получить заказ с продуктами
def get_orders_with_products(conn, user_id):
    with conn.cursor() as cursor:
        cursor.execute("""
        SELECT
        orders.id,
        products.name,
        products.price,
        order_items.quantity
        FROM orders
        INNER JOIN order_items ON orders.id = order_items.order_id
        INNER JOIN products ON order_items.product_id = products.id
        WHERE orders.user_id = %s
        """, 
        (user_id,))
        results = cursor.fetchall()
    
    return results


# Получить статистику по заказам с группировкой по Юзерам
def get_order_statistics(conn):
    with conn.cursor() as cursor:
        cursor.execute("""
        SELECT user_id, 
        COUNT(*) as order_count, 
        SUM(total) as total_sum
        FROM orders
        GROUP BY user_id
        ORDER BY total_sum DESC
        """)
        results = cursor.fetchall()
    
    return results


# Получить историю заказов Юзера
def get_user_order_history(conn, user_id):
    with conn.cursor() as cursor:
        cursor.execute('''
        SELECT 
        orders.total, 
        order_items.quantity,
        products.price, 
        products.name 
        FROM orders 
        INNER JOIN order_items ON orders.id=order_items.order_id
        INNER JOIN products ON products.id=order_items.product_id
        WHERE orders.user_id = %s 
        ORDER BY orders.id DESC
        ''',
        (user_id,))
        order_history = cursor.fetchall() 
     
    return order_history


# Получить топ-5 продуктов
def get_top_products(conn, limit=5):
    with conn.cursor() as cursor:
        cursor.execute('''
        SELECT products.name, 
        SUM(order_items.quantity) as orders_sum 
        FROM order_items 
        INNER JOIN products ON order_items.product_id=products.id 
        GROUP BY products.name 
        ORDER BY orders_sum DESC
        LIMIT %s''',
        (limit,)
        )
        top_products=cursor.fetchall()
    
    return top_products