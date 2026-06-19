inventory = []

RESTOCK_THRESHOLD = 10


# Add product
def add_product():
    name = input("Enter product name: ").title()
    category = input("Enter category: ").title()
    price = float(input("Enter price: £"))
    quantity = int(input("Enter quantity in stock: "))

    product = {
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity
    }

    inventory.append(product)
    print(f"{name} added successfully!")


# Update quantity
def update_quantity():
    name = input("Enter product name to update: ").title()

    for product in inventory:
        if product["name"] == name:
            new_qty = int(input("Enter new quantity: "))
            product["quantity"] = new_qty
            print("Quantity updated successfully!")
            return

    print("Product not found!")


# Remove product
def remove_product():
    name = input("Enter product name to remove: ").title()

    for product in inventory:
        if product["name"] == name:
            inventory.remove(product)
            print("Product removed successfully!")
            return

    print("Product not found!")


# Display low stock items (list comprehension)
def low_stock():
    low_items = [p for p in inventory if p["quantity"] < RESTOCK_THRESHOLD]

    print("=== LOW STOCK ITEMS (Below 10 units) ===")
    if not low_items:
        print("No low stock items.")
        return

    for p in low_items:
        print(f"{p['name']} - {p['quantity']} units")


# Group by category + stock value
def category_report():
    category_data = {}

    for product in inventory:
        cat = product["category"]
        value = product["price"] * product["quantity"]

        if cat not in category_data:
            category_data[cat] = 0

        category_data[cat] += value

    print("=== CATEGORY STOCK VALUE ===")
    for cat, total in category_data.items():
        print(f"{cat}: £{total:.2f}")


# Sort inventory
def sort_inventory():
    print("=== SORTED BY PRICE (LOW → HIGH) ===")
    low_high = sorted(inventory, key=lambda x: x["price"])

    for p in low_high:
        print(f"{p['name']:15} £{p['price']:.2f} | Qty: {p['quantity']}")

    print("=== SORTED BY PRICE (HIGH → LOW) ===")
    high_low = sorted(inventory, key=lambda x: x["price"], reverse=True)

    for p in high_low:
        print(f"{p['name']:15} £{p['price']:.2f} | Qty: {p['quantity']}")


# Main menu
while True:
    print("===== INVENTORY SYSTEM =====")
    print("1. Add Product")
    print("2. Update Quantity")
    print("3. Remove Product")
    print("4. Show Low Stock Items")
    print("5. Category Stock Value Report")
    print("6. Sort Inventory by Price")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        update_quantity()

    elif choice == "3":
        remove_product()

    elif choice == "4":
        low_stock()

    elif choice == "5":
        category_report()

    elif choice == "6":
        sort_inventory()

    elif choice == "7":
        print("Goodbye! Inventory system closed.")
        break

    else:
        print("Invalid choice. Try again.")