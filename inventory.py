"""
OOP Syntehesis Project - Inventory Management

OVERVIEW:
Load shoe stock data from a file into memory.
Store full stock inventory as a list.
Display a menu for the user to choose an action.
Allow the user to view all stock items.
Allow the user to add, restock, remove, or delete stock items.
Allow the user to search for a product by code.
Calculate and display the value of each stock item.
Identify and display the items with the highest or lowest quantities.
Save all changes back to the inventory file.
End the program when the user chooses to exit.
"""

import os

# ========Program configurations==========

'''
Set currency symbol here
'''
CURRENCY = "$"

'''
Force inventory.txt to be read from the same folder as where the script is
'''
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INVENTORY_FILE = os.path.join(BASE_DIR, "inventory.txt")

# ========The beginning of the class==========


class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        """
        Initialise a Shoe object.

        Args:
            country (str): Country of the stock record.
            code (str): SKU code.
            product (str): Product name.
            cost (float): Cost per item.
            quantity (int): Quantity in stock.
        """
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    def get_cost(self):
        """Returns the cost of the shoe."""
        return self.cost

    def get_quantity(self):
        """Returns the quantity of the shoe."""
        return self.quantity

    def __str__(self):
        """Returns a readable string representation of the shoe."""
        value = self.cost * self.quantity
        return (
            f"Country:  {self.country}\n"
            f"Code:     {self.code}\n"
            f"Product:  {self.product}\n"
            f"Cost:     {CURRENCY}{self.cost:.2f}\n"
            f"Quantity: {self.quantity}\n"
            f"Value:    {CURRENCY}{value:.2f}"
        )


# =============Shoe list===========
'''
This list will be used to store the imported inventory.
'''
shoe_list = []


# ===========General defensive functions===========
def safe_int(prompt):
    """Prompt until a valid non-negative integer is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if value < 0:
                print("Please enter a value of 0 or greater.")
                continue
            return value
        except ValueError:
            print("Please enter a whole number (e.g., 0, 12, 250).")


def safe_float(prompt):
    """Prompt until a valid non-negative float is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value < 0:
                print("Please enter a value of 0 or greater.")
                continue
            return value
        except ValueError:
            print("Please enter a number (e.g., 199.99, 2500).")


def find_shoe_by_code(code):
    """Return a Shoe object if code matches (case-insensitive), else None."""
    code = code.strip().lower()
    for shoe in shoe_list:
        if shoe.code.lower() == code:
            return shoe
    return None


def write_shoes_to_file():
    """Overwrite inventory.txt with the current contents of shoe_list."""
    try:
        with open(INVENTORY_FILE, "w", encoding="utf-8") as f:
            f.write("Country,Code,Product,Cost,Quantity\n")
            for shoe in shoe_list:
                f.write(
                    f"{shoe.country},{shoe.code},{shoe.product},{shoe.cost},"
                    f"{shoe.quantity}\n"
                )
    except OSError as e:
        print(f"Error writing to '{INVENTORY_FILE}': {e}")


# ==========Functions outside the class==============
def read_shoes_data():
    '''
    This function will open the file inventory.txt
    and read the data from this file, then create a shoes object with this data
    and append this object into the shoes list. One line in this file
    represents data to create one object of shoes. You must use the try-except
    in this function for error handling. Remember to skip the first line using
    your code.
    '''
    shoe_list.clear()

    try:
        with open(INVENTORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()

        if not lines:
            print(f"'{INVENTORY_FILE}' is empty.")
            return

        # Skip header line
        for line_num, line in enumerate(lines[1:], start=2):
            line = line.strip()
            if not line:
                continue

            parts = [p.strip() for p in line.split(",")]
            if len(parts) != 5:
                print(f"Skipping malformed line {line_num}: {line}")
                continue

            country, code, product, cost_str, qty_str = parts

            try:
                cost = float(cost_str)
                quantity = int(qty_str)
                if cost < 0 or quantity < 0:
                    print(
                        f"Skipping negative values on line {line_num}: {line}"
                    )
                    continue
            except ValueError:
                print(f"Skipping non-numeric cost/quantity on line "
                      f"{line_num}: {line}")
                continue

            shoe_list.append(Shoe(country, code, product, cost, quantity))

        print(f"Loaded {len(shoe_list)} shoe records.")

    except FileNotFoundError:
        print(f"'{INVENTORY_FILE}' not found. Creating a new file with a "
              "header...")
        write_shoes_to_file()
    except OSError as e:
        print(f"Error reading '{INVENTORY_FILE}': {e}")


def add_new_item():
    '''
    This function will allow a user to capture data
    about a shoe and use this data to create a shoe object
    and append this object inside the shoe list.
    '''
    print("\n--- Capture New Shoe ---")
    country = input("Country: ").strip()
    code = input("Code (SKU): ").strip()
    product = input("Product: ").strip()
    cost = safe_float("Cost: ")
    quantity = safe_int("Quantity: ")

    if not country or not code or not product:
        print("Country, code, and product cannot be blank. Cancelled.")
        return

    if find_shoe_by_code(code) is not None:
        print(f"A shoe with code '{code}' already exists. Cancelled.")
        return

    shoe_list.append(Shoe(country, code, product, cost, quantity))
    write_shoes_to_file()
    print(f"Added '{product}' ({code}). Changes saved.")


def view_all():
    '''
    This function will iterate over the shoes list and
    print the details of the shoes returned from the __str__
    function.
    '''
    if not shoe_list:
        print("No data loaded. Choose 'read' first.")
        return

    print("\n--- All Shoes ---")
    for shoe in shoe_list:
        print(shoe)
        print("-" * 40)


def re_stock():
    '''
    This function will find the shoe object with the lowest quantity,
    which is the shoes that need to be re-stocked. Ask the user if they
    want to add this quantity of shoes and then update it.
    This quantity should be updated on the file for this shoe.
    '''
    if not shoe_list:
        print("No data loaded. Choose 'read' first.")
        return

    lowest = min(shoe_list, key=lambda s: s.quantity)

    print("\n--- Lowest Quantity Item ---")
    print(lowest)

    choice = input("\nRestock this item? (y/n): ").strip().lower()
    if choice != "y":
        print("Restock cancelled.")
        return

    add_qty = safe_int("How many units to add?: ")
    lowest.quantity += add_qty

    write_shoes_to_file()
    print(
        f"Updated {lowest.code} quantity to {lowest.quantity}. Changes Saved."
    )


def search_shoe():
    '''
     This function will search for a shoe from the list
     using the shoe code and return this object so that it will be printed.
    '''
    if not shoe_list:
        print("No data loaded. Choose 'read' first.")
        return

    code = input("Enter shoe code to search: ").strip()
    if not code:
        print("Code cannot be blank.")
        return

    found = find_shoe_by_code(code)
    if found is None:
        print(f"No shoe found with code '{code}'.")
        return

    print("\n--- Shoe Found ---")
    print(found)


def value_per_item():
    '''
    This function will calculate the total value for each item.
    Please keep the formula for value in mind: value = cost * quantity.
    Print this information on the console for all the shoes.
    '''
    if not shoe_list:
        print("No data loaded. Choose 'read' first.")
        return

    print("\n--- Value Per Item (Cost * Quantity) [USD] ---")
    for shoe in shoe_list:
        value = shoe.cost * shoe.quantity
        print(f"{shoe.code} | {shoe.product} | Value: {CURRENCY}{value:.2f}")


def highest_qty():
    '''
    Write code to determine the product with the highest quantity and
    print this shoe as being for sale.
    '''
    if not shoe_list:
        print("No data loaded. Choose 'read' first.")
        return

    highest = max(shoe_list, key=lambda s: s.quantity)
    print("\n🔥 --- Highest Quantity Item (For Sale!) ---")
    print(highest)


def remove_stock():
    """
    Remove stock from an existing shoe item by code.
    Updates the inventory file after changes.
    """
    if not shoe_list:
        print("No data loaded. Choose 'read' first.")
        return

    code = input("Enter shoe code to remove stock from: ").strip()
    if not code:
        print("Code cannot be blank.")
        return

    shoe = find_shoe_by_code(code)
    if shoe is None:
        print(f"No shoe found with code '{code}'.")
        return

    print("\n--- Item Selected ---")
    print(shoe)

    remove_qty = safe_int("How many units to remove?: ")

    if remove_qty == 0:
        print("No stock removed.")
        return

    if remove_qty > shoe.quantity:
        print(
            f"Cannot remove {remove_qty}. Only {shoe.quantity} in stock.\n"
        )
        return

    shoe.quantity -= remove_qty
    write_shoes_to_file()
    print(f"Removed {remove_qty} units. New quantity for {shoe.code} is "
          f"{shoe.quantity}. Changes Saved.")


def delete_item():
    """
    Delete a shoe item from the inventory by code.
    Updates inventory.txt after deletion.
    """
    if not shoe_list:
        print("No data loaded. Choose 'read' first.")
        return

    code = input("Enter shoe code to DELETE: ").strip()
    if not code:
        print("Code cannot be blank.")
        return

    shoe = find_shoe_by_code(code)
    if shoe is None:
        print(f"No shoe found with code '{code}'.")
        return

    print("\n--- Item Selected for Deletion ---")
    print(shoe)

    confirm = input("\nType DELETE & ENTER to confirm, or just press "
                    "ENTER to cancel): ").strip()
    if confirm != "DELETE":
        print("Deletion cancelled.")
        return

    shoe_list.remove(shoe)
    write_shoes_to_file()
    print(f"Deleted item '{shoe.product}' ({shoe.code}) and saved to file.")


# ==========Main Menu=============
'''
Create a menu that executes each function above.
This menu should be inside the while loop. Be creative!
'''


def main():
    while True:
        print(
            "\n=== Nike Warehouse Inventory Menu ===\n"
            "1. Read shoes data (load inventory.txt)\n"
            "2. View all shoes\n"
            "3. Add new stock item\n"
            "4. Restock lowest quantity\n"
            "5. Remove stock by code\n"
            "6. Search shoe by code\n"
            "7. Show value per item\n"
            "8. Show highest quantity item\n"
            "9. Delete stock item by code\n"
            "0. Exit"
        )

        choice = input("Choose an option: ").strip()

        if choice == "1":
            read_shoes_data()
        elif choice == "2":
            view_all()
        elif choice == "3":
            add_new_item()
        elif choice == "4":
            re_stock()
        elif choice == "5":
            remove_stock()
        elif choice == "6":
            search_shoe()
        elif choice == "7":
            value_per_item()
        elif choice == "8":
            highest_qty()
        elif choice == "9":
            delete_item()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter value from 0–9.")


if __name__ == "__main__":
    main()
