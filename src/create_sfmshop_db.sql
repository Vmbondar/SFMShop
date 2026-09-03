-- Удаляем таблицы если существуют 
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS users;

-- Создаём таблицы
CREATE TABLE users (
    id SERIAL PRIMARY KEY, 
    name VARCHAR(100) NOT NULL, 
    email VARCHAR(100) UNIQUE
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY, 
    name VARCHAR(200) NOT NULL, 
    price DECIMAL(10,2) NOT NULL, 
    quantity INTEGER DEFAULT 0
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY, 
    user_id INTEGER REFERENCES users(id), 
    total DECIMAL(10,2), 
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE order_items (
    id SERIAL PRIMARY KEY, 
    order_id INTEGER REFERENCES orders(id), 
    product_id INTEGER REFERENCES products(id), 
    quantity INTEGER
);

--  Тестовые данные
INSERT INTO users (name, email) VALUES
    ('Иван', 'ivan@test.ru'),
    ('Мария', 'maria@test.ru'),
    ('Алексей', 'alex@test.ru');

INSERT INTO products (name, price, quantity) VALUES
    ('Ноутбук', 5000, 10),
    ('Клавиатура', 3000, 20),
    ('Мышь', 1500, 20),
    ('Камера', 5000, 10),
    ('Микрофон', 2000, 10);

INSERT INTO orders (user_id, total) VALUES
    (1, 53000),
    (3, 10000);

INSERT INTO order_items (order_id, product_id, quantity) VALUES
    (1,1,1),
    (1,2,1),
    (2,3,2),
    (2,4,1),
    (2,5,1);