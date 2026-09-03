import os
import psycopg2

# Подключение к БД
def connect_to_db():
    return psycopg2.connect(
        host="localhost",
        database="sfmshop",
        user="vadimbondar",
        password=os.environ.get("DB_PASSWORD", "password")
        )


# Добавить продукт
def add_product(conn, name, price, quantity):
    with conn.cursor() as cursor:
        cursor.execute(
            "INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)",
            (name, price, quantity)
            )
    conn.commit()
    
    print(f"Товар добавлен: {name}, {price}, {quantity}")


# Получить все продукты
def get_all_products(conn):
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM products")
        products = cursor.fetchall()
    
    return products


# Изменить цену продукта
def update_product_price(conn, product_id, new_price):
    with conn.cursor() as cursor:
        cursor.execute(
            "UPDATE products SET price = %s WHERE id = %s",
            (new_price, product_id)
            )
    conn.commit()
    
    print(f"Цена обновлена: {new_price}")


# Получить товар по id
def get_product_by_id(conn, product_id):
    with conn.cursor() as cursor:
        cursor.execute(
            'SELECT * FROM products WHERE id = %s',
            (product_id,)
        )
        product_by_id = cursor.fetchone()
    
    if product_by_id is not None:
        return {
            'id': product_by_id[0], 
            'name': product_by_id[1], 
            'price': product_by_id[2], 
            'quantity': product_by_id[3]
            }
    else:
        return None
    

def update_product(conn, product_id, name, price, quantity):
    with conn.cursor() as cursor:
        cursor.execute(
            'UPDATE products SET name = %s, price = %s, quantity = %s WHERE id = %s',
            (name, price, quantity, product_id)
        )

    if cursor.rowcount == 0:
        return None
    
    else:
        conn.commit()
        return True
    


def delete_product(conn, product_id):
    with conn.cursor() as cursor:
        cursor.execute(
            'DELETE FROM products WHERE id = %s',
            (product_id,)
        )
        deleted_product_count = cursor.rowcount

    if deleted_product_count == 0:
        return None
    else:
        conn.commit()
    
    return deleted_product_count


# Создать Юзера
def create_user(conn, name, email):
    with conn.cursor() as cursor:
        cursor.execute(
            'INSERT INTO users (name, email) VALUES (%s,%s)', 
            (name, email)
        )
    conn.commit()
    
    print(f'Пользователь {name} с email {email} добавлен')


# Получить Юзера по id
def get_user_by_id(conn, user_id):
    with conn.cursor() as cursor:
        cursor.execute(
            'SELECT * FROM users WHERE id=%s', 
            (user_id,)
        )
        user_by_id = cursor.fetchone()
    
    if user_by_id is not None:
        return {'id': user_by_id[0], 'name': user_by_id[1], 'email': user_by_id[2]}
    else:
        return None
    

# Создать заказ
def create_order(conn, user_id, total):
    with conn.cursor() as cursor:
        cursor.execute(
            'INSERT INTO orders (user_id, total) VALUES (%s,%s)',
            (user_id, total)
        )
    conn.commit()
    
    print(f'Заказ {user_id} на сумму {total} создан')


# Получить заказы Юзера
def get_user_orders(conn, user_id):
    with conn.cursor() as cursor:
        cursor.execute(
            'SELECT * FROM orders WHERE user_id=%s',
            (user_id,)
        )
        user_orders = cursor.fetchall()
    
    return user_orders


# Удалить заказ
def delete_order(conn, order_id):
    with conn.cursor() as cursor:
        cursor.execute(
            'DELETE FROM orders WHERE id=%s',
            (order_id,)
        )
        deleted_order_count = cursor.rowcount
    conn.commit()
    
    return deleted_order_count


