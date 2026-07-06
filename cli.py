import requests
import sys

BASE_URL = "http://localhost:5000"

def view_all():
    """View all inventory items"""
    res = requests.get(f"{BASE_URL}/inventory")
    items = res.json()
    if not items:
        print("No items in inventory.")
        return
    print("\n--- INVENTORY ---")
    for item in items:
        print(f"[{item['id']}] {item['product_name']} | "
              f"Brand: {item['brands']} | "
              f"Price: ${item['price']} | "
              f"Stock: {item['stock']}")
    print("-----------------\n")

def view_one(id):
    """View a single item by ID"""
    res = requests.get(f"{BASE_URL}/inventory/{id}")
    if res.status_code == 404:
        print("Item not found.")
        return
    item = res.json()
    print(f"\n--- ITEM #{item['id']} ---")
    for key, value in item.items():
        print(f"{key}: {value}")
    print("-------------------\n")

def add_item():
    """Add a new inventory item"""
    print("\n--- ADD NEW ITEM ---")
    product_name = input("Product name: ").strip()
    brands       = input("Brand: ").strip()
    barcode      = input("Barcode: ").strip()
    ingredients  = input("Ingredients: ").strip()
    category     = input("Category: ").strip()

    try:
        price = float(input("Price: "))
        stock = int(input("Stock quantity: "))
    except ValueError:
        print("Invalid price or stock. Please enter numbers.")
        return

    payload = {
        "product_name": product_name,
        "brands": brands,
        "barcode": barcode,
        "ingredients": ingredients,
        "category": category,
        "price": price,
        "stock": stock,
    }

    res = requests.post(
        f"{BASE_URL}/inventory",
        json=payload,
        headers={"Content-Type": "application/json"}
    )

    if res.status_code == 201:
        print(f" Item added: {res.json()['product_name']}")
    else:
        print(f" Error: {res.json()}")

def update_item(id):
    """Update price or stock of an item"""
    print(f"\n--- UPDATE ITEM #{id} ---")
    print("What do you want to update?")
    print("1. Price")
    print("2. Stock")
    choice = input("Enter choice (1/2): ").strip()

    payload = {}
    try:
        if choice == "1":
            payload["price"] = float(input("New price: "))
        elif choice == "2":
            payload["stock"] = int(input("New stock: "))
        else:
            print("Invalid choice.")
            return
    except ValueError:
        print("Invalid input.")
        return

    res = requests.patch(
        f"{BASE_URL}/inventory/{id}",
        json=payload,
        headers={"Content-Type": "application/json"}
    )

    if res.status_code == 200:
        print(f" Item updated successfully.")
    elif res.status_code == 404:
        print(" Item not found.")
    else:
        print(f" Error: {res.json()}")

def delete_item(id):
    """Delete an item by ID"""
    confirm = input(f"Are you sure you want to delete item #{id}? (yes/no): ")
    if confirm.lower() != "yes":
        print("Cancelled.")
        return

    res = requests.delete(f"{BASE_URL}/inventory/{id}")
    if res.status_code == 200:
        print(f" Item #{id} deleted.")
    elif res.status_code == 404:
        print(" Item not found.")

def search_api(barcode):
    """Search OpenFoodFacts by barcode"""
    print(f"\nSearching for barcode: {barcode}...")
    res = requests.get(f"{BASE_URL}/search/{barcode}")
    if res.status_code == 200:
        product = res.json()
        print("\n--- PRODUCT FOUND ---")
        for key, value in product.items():
            print(f"{key}: {value}")
        print("---------------------\n")
    else:
        print(" Product not found on OpenFoodFacts.")

def main():
    while True:
        print("\n=== INVENTORY MANAGEMENT SYSTEM ===")
        print("1. View all items")
        print("2. View one item")
        print("3. Add new item")
        print("4. Update item")
        print("5. Delete item")
        print("6. Search product by barcode (OpenFoodFacts)")
        print("7. Exit")

        choice = input("Enter choice (1-7): ").strip()

        if choice == "1":
            view_all()
        elif choice == "2":
            id = input("Enter item ID: ").strip()
            view_one(id)
        elif choice == "3":
            add_item()
        elif choice == "4":
            id = input("Enter item ID to update: ").strip()
            update_item(id)
        elif choice == "5":
            id = input("Enter item ID to delete: ").strip()
            delete_item(id)
        elif choice == "6":
            barcode = input("Enter barcode: ").strip()
            search_api(barcode)
        elif choice == "7":
            print("Goodbye!")
            sys.exit()
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()