"""
this file save the functions for the CSV table
"""

import csv

#save the inventory as a CSV table
def save_csv(inventory, path, include_header=True):
    if not inventory:
        print("Inventory is empty, nothing to save.")
        return
    try:
        with open('files/inventory.csv', 'w', newline="", encoding="utf-8") as f:
            fieldnames = ["name", "price", "amount"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)

            if include_header:
                writer.writeheader()

            writer.writerows(inventory)

        print(f"Inventory saved in: {files/inventory.csv}")

    except Exception as e:
        print("Error saving file:", e)


#this funtion will read the file, validate the info and return a clean list

def load_csv(path):
    inventory = []
    invalid_rows = 0

    try:
        with open(path, 'r', newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # validate header
            if reader.fieldnames != ["name", "price", "amount"]:
                print("Invalid file header")
                return []

            for row in reader:
                try:
                    # convert values
                    name_product = row["name"]
                    price_product = float(row["price"])
                    amount_product = int(row["amount"])

                    # validate non-negative
                    if price_product < 0 or amount_product < 0:
                        invalid_rows += 1
                        continue

                    product = {
                        "name": name_product,
                        "price": price_product,
                        "amount": amount_product
                    }

                    inventory.append(product)

                except:
                    invalid_rows += 1

        print(f"Loaded products: {len(inventory)}")
        print(f"Invalid rows skipped: {invalid_rows}")

        return inventory

    except FileNotFoundError:
        print("File not found")
        return []

    except UnicodeDecodeError:
        print("Encoding error in file")
        return []

    except Exception as e:
        print("Error:", e)
        return []
