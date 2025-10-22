from database import get_connection

def get_menu():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id, name, price, category FROM menu_items")
    items = cursor.fetchall()

    cursor.close()
    conn.close()
    return items


def create_order(customer_id, delivery_address, items):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        insert_order_query = """
                             INSERT INTO orders (customer_id, employee_id, order_time, status, delivery_address)
                             VALUES (%s, NULL, NOW(), 'new', %s) \
                             """
        cursor.execute(insert_order_query, (customer_id, delivery_address))

        order_id = cursor.lastrowid

        insert_item_query = """
                            INSERT INTO order_items (order_id, item_id, quantity, price)
                            VALUES (%s, %s, %s, (SELECT price FROM menu_items WHERE id = %s)) \
                            """
        for item_id, quantity in items:
            cursor.execute(insert_item_query, (order_id, item_id, quantity, item_id))

        conn.commit()

        return order_id

    except Exception as e:
        conn.rollback()
        print("Order creation error:", e)
        return None

    finally:
        cursor.close()
        conn.close()

def assign_order(order_id: int, employee_id: int) -> bool:
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT status FROM orders WHERE id = %s", (order_id,))
        result = cursor.fetchone()
        if not result:
            return False
        current_status = result[0]
        if current_status != 'new':
            print("Заказ уже взят")
            return False

        cursor.execute("""UPDATE orders
        SET status = 'in_progress', employee_id = %s
        WHERE id = %s""", (employee_id, order_id))
        conn.commit()
        return True

    except Exception as e:
        conn.rollback()
        print("Error assigning the order", e)
        return False

    finally:
        cursor.close()
        conn.close()

def mark_order_delivered(order_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT status FROM orders WHERE id = %s", (order_id,))
        result = cursor.fetchone()
        if not result:
            return False
        current_status = result[0]
        if current_status != 'in_progress':
            print("Order is not in process")
            return False

        cursor.execute("""UPDATE orders
        SET status = 'delivered'
        WHERE id = %s""", (order_id,))
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print("Operation error: ", e)
        return False
    finally:
        cursor.close()
        conn.close()

def get_orders_by_status(status: str):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
                    SELECT o.id, c.name AS customer_name, o.delivery_address, o.status, o.order_time, e.name AS employee_name
                    FROM orders o
                    JOIN customers c ON o.customer_id = c.id
                    LEFT JOIN employees e ON o.employee_id = e.id
                    WHERE o.status = %s
                    ORDER BY o.order_time
                """, (status,))

        columns = [desc[0] for desc in cursor.description]
        result = [dict(zip(columns, row)) for row in cursor.fetchall()]

        return result

    except Exception as e:
        print("Operation error: ", e)
    finally:
        cursor.close()
        conn.close()


def view_customers():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT id, name, phone, address, registered_at FROM customers")
        customers = cursor.fetchall()

        return customers

    except Exception as e:
        print("Operation error: ", e)

    finally:
        cursor.close()
        conn.close()

def view_employees():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT id, name, position, phone, hired_at FROM employees")
        employees = cursor.fetchall()

        return employees

    except Exception as e:
        print("Operation error: ", e)

    finally:
        cursor.close()
        conn.close()


def add_item_to_the_menu(name, description, price, category):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""INSERT INTO menu_items (name, description, price, category)
        VALUES (%s, %s, %s, %s)""",(name,description,price,category))

        conn.commit()
        return True

    except Exception as e:
        conn.rollback()
        print("Operation error: ", e)
        return False

    finally:
        cursor.close()
        conn.close()

def add_customer(name, phone, address, registered_at):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""INSERT INTO customers (name, phone, address, registered_at)
        VALUES (%s, %s, %s, %s)""",(name,phone,address,registered_at))
        conn.commit()
        return True

    except Exception as e:
        conn.rollback()
        print("Operation error: ", e)
        return False

    finally:
        cursor.close()
        conn.close()


def add_employee(name, position, phone, hired_at):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""INSERT INTO employees (name, position, phone, hired_at)
        VALUES (%s, %s, %s, %s)""",(name,position,phone,hired_at))
        conn.commit()
        return True

    except Exception as e:
        conn.rollback()
        print("Operation error: ", e)
        return False

    finally:
        cursor.close()
        conn.close()
