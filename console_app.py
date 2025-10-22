from server import (get_menu, create_order, assign_order,
mark_order_delivered, get_orders_by_status, view_customers, view_employees, add_item_to_the_menu,
add_customer, add_employee)


def display_menu():
    print("\n=== CAFE MENU ===")
    menu_items = get_menu()
    for item in menu_items:
        print(f"{item['id']}. {item['name']} - ${item['price']} ({item['category']})")


def create_order_console():
    print("\n=== CREATE ORDER ===")
    customer_id = input("Customer ID: ")
    delivery_address = input("Delivery address: ")

    display_menu()
    items = []
    while True:
        item_id = input("Enter item ID (or 'done' to finish): ")
        if item_id.lower() == 'done':
            break
        quantity = input("Quantity: ")
        items.append((int(item_id), int(quantity)))

    order_id = create_order(int(customer_id), delivery_address, items)
    if order_id:
        print(f"Order created! Order ID: {order_id}")
    else:
        print("Error creating order")


def view_orders_by_status():
    print("\n=== VIEW ORDERS ===")
    status = input("Enter status (new, in_progress, delivered): ")
    orders = get_orders_by_status(status)

    if not orders:
        print("No orders with this status")
        return

    for order in orders:
        print(f"\nOrder #{order['id']}")
        print(f"Customer: {order['customer_name']}")
        print(f"Address: {order['delivery_address']}")
        print(f"Status: {order['status']}")
        print(f"Order time: {order['order_time']}")
        print(f"Employee: {order['employee_name'] or 'Not assigned'}")


def assign_order_console():
    print("\n=== ASSIGN ORDER TO EMPLOYEE ===")
    order_id = input("Order ID: ")
    employee_id = input("Employee ID: ")

    if assign_order(int(order_id), int(employee_id)):
        print("Order successfully assigned")
    else:
        print("Failed to assign order")


def mark_delivered_console():
    print("\n=== MARK ORDER AS DELIVERED ===")
    order_id = input("Order ID: ")

    if mark_order_delivered(int(order_id)):
        print("Order marked as delivered")
    else:
        print("Failed to update order status")


def add_to_menu():
    print("\n=== ADD ITEM TO MENU ===")

    name = input("Enter new item name: ")
    description = input("Enter item description: ")
    price = input("Enter item price: ")
    category = input("Enter item category: ")

    if add_item_to_the_menu(name, description, price, category):
        print("Item successfully added")


def display_customers():
    print("\n=== CUSTOMERS ===")

    customers = view_customers()

    if not customers:
        return

    for customer in customers:
        print(f"\nID: {customer['id']}")
        print(f"Name: {customer['name']}")
        print(f"Phone: {customer['phone']}")
        print(f"Address: {customer['address']}")
        print(f"Registered: {customer['registered_at']}")



def display_employees():
    print("\n=== EMPLOYEES ===")

    employees = view_employees()

    if not employees:
        return

    for employee in employees:
        print(f"\nID: {employee['id']}")
        print(f"Name: {employee['name']}")
        print(f"Position: {employee['position']}")
        print(f"Phone: {employee['phone']}")
        print(f"Hired: {employee['hired_at']}")


def new_customer():
    print("\n=== NEW CUSTOMER ===")
    name = input("Enter new customer name: ")
    phone = input("Enter new customer phone: ")
    address = input("Enter new customer address: ")
    registered_at = input("Enter new customer registration date: ")

    if add_customer(name, phone, address, registered_at):
        print("Customer successfully added")


def new_employee():
    print("\n=== NEW EMPLOYEE ===")
    name = input("Enter new employee name: ")
    position = input("Enter new employee position: ")
    phone = input("Enter new employee phone: ")
    hired_at = input("Enter new employee hiring date: ")

    if add_employee(name, position, phone, hired_at):
        print("Employee successfully added")


def main():
    while True:
        print("\n=== CAFE MANAGEMENT SYSTEM ===")
        print("1. Show menu")
        print("2. Create order")
        print("3. View orders by status")
        print("4. Assign order to employee")
        print("5. Mark order as delivered")
        print("6. Add item to the menu")
        print("7. View customers")
        print("8. View employees")
        print("9. Add customer")
        print("10. Add employee")
        print("11. Exit")

        choice = input("Select an option: ")

        if choice == '1':
            display_menu()
        elif choice == '2':
            create_order_console()
        elif choice == '3':
            view_orders_by_status()
        elif choice == '4':
            assign_order_console()
        elif choice == '5':
            mark_delivered_console()
        elif choice == '6':
            add_to_menu()
        elif choice == '7':
            display_customers()
        elif choice == '8':
            display_employees()
        elif choice == '9':
            new_customer()
        elif choice == '10':
            new_employee()
        elif choice == '11':
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()