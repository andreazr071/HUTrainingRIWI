"""
This function allows me to add a product, and then display it reflected in the inventory list.
"""

#add product function
def add_product(inventory):
    name_product = input("name: ")
    price_product = int(input("price: "))
    amount_product = int(input("amount: "))

    product = {
        "name": name_product,
        "price": price_product,
        "amount": amount_product
    }

    inventory.append(product)
    print("Product added successfully!")

#show inventary function
"""
This function allows me to show the inventory, just print the info, it won't add any more items.
"""
def show_inventory(inventory):
    for product in inventory:
        print(product)


#find a product in the inventory
"""
This function allows me to search an item in the inventory, if is found it will return the name of the item
if not, it will return None
"""
def find_product(inventory, name):
    for product in inventory:
        if product["name"] == name:
            return product
    return None


#update a product in the inventory
"""
This function allows me to update an item in the inventory, the user can update the item's price
if  it's given, or the amount if it's given, if not, it wont change 
"""
def update_product(inventory, name, new_price=None, new_amount=None):
    for product in inventory:
        if product["name"] == name:
            
            if new_price is not None:
                product["price"] = new_price

            if new_amount is not None:
                product["amount"] = new_amount

            print("Product updated successfully!")
            return

    print("Product not found")

#delete a product in the inventory
"""
This function allows me to delete an item in the inventory, it will find 
a item for its name, if it exist it will remove it from the inventory, if not it will show a message
"""
def delete_product(inventory, name):
    for product in inventory:
        if product["name"] == name:
            inventory.remove(product)
            print("Product deleted successfully!")
            return

    print("Product not found")
