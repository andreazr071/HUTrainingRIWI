
from services import add_product, show_inventory, find_product, update_product, delete_product

inventory = []

while True:
    print("\n--- MENU ---")
    print("1. Add product")
    print("2. Show inventory")
    print("3. Search product")
    print("4. Update product")
    print("5. Delete product")
    print("6. Save CSV")
    print("7. Load CSV")
    print("0. Exit")

    option = input("Choose an option: ")

    if option == "1":
        add_product(inventory)

    elif option == "2":
        show_inventory(inventory)

    elif option == "3":
        name = input("Enter product name: ")
        result = find_product(inventory, name)
        if result:
            print(result)
        else:
            print("Product not found")

    elif option == "4":
        name = input("Enter product name: ")
        price = input("New price (leave empty if no change): ")
        amount = input("New amount (leave empty if no change): ")

        price = float(price) if price else None
        amount = int(amount) if amount else None

        update_product(inventory, name, price, amount)

    elif option == "5":
        name = input("Enter product name: ")
        delete_product(inventory, name)

    elif option == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid option")

