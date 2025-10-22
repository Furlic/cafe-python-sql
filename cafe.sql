CREATE DATABASE IF NOT EXISTS cafe;
USE cafe;

CREATE TABLE IF NOT EXISTS customers (
id INT PRIMARY KEY AUTO_INCREMENT,
name VARCHAR(100),
phone VARCHAR(20),
address VARCHAR(255),
registered_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS employees (
id INT PRIMARY KEY AUTO_INCREMENT,
name VARCHAR(100),
position VARCHAR(50),
phone VARCHAR(20),
hired_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS menu_items (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100),
  description TEXT,
  price DECIMAL(10, 2),
  category VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS orders (
id INT PRIMARY KEY AUTO_INCREMENT,
customer_id INT,
employee_id INT,
order_time DATETIME DEFAULT CURRENT_TIMESTAMP,
status ENUM('new', 'in_progress', 'delivered', 'cancelled'),
delivery_address VARCHAR(255),

FOREIGN KEY (customer_id) REFERENCES customers(id),
FOREIGN KEY (employee_id) REFERENCES employees(id)
);

CREATE TABLE IF NOT EXISTS order_items (
id INT PRIMARY KEY AUTO_INCREMENT,
order_id INT,
item_id INT,
quantity INT,
price DECIMAL(10, 2),

FOREIGN KEY (order_id) REFERENCES orders(id),
FOREIGN KEY (item_id) REFERENCES menu_items(id)
);

CREATE TABLE IF NOT EXISTS daily_specials (
id INT PRIMARY KEY AUTO_INCREMENT,
menu_item_id INT,
discount_date DATE,
discount_percent DECIMAL(5,2),

FOREIGN KEY (menu_item_id) REFERENCES menu_items(id)
);

CREATE TABLE IF NOT EXISTS payments (
id INT PRIMARY KEY AUTO_INCREMENT,
order_id INT,
amount DECIMAL(10, 2),
method ENUM('cash', 'card'),
paid_at DATETIME DEFAULT CURRENT_TIMESTAMP,

FOREIGN KEY (order_id) REFERENCES orders(id)
);
