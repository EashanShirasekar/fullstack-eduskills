"""Practical application: inventory system using classes, encapsulation, composition"""


class Product:
    def __init__(self, product_id, name, price, quantity_in_stock=0):
        self.__product_id = product_id
        self.__name = name
        self.__price = price
        self.__quantity_in_stock = quantity_in_stock
        print(f"Product '{self.__name}' (ID: {self.__product_id}) created. "
              f"Initial stock: {self.__quantity_in_stock}")

    # --- getters ---
    def get_product_id(self):
        return self.__product_id

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity_in_stock

    # --- stock management ---
    def add_stock(self, quantity):
        if quantity > 0:
            self.__quantity_in_stock += quantity
            print(f"Added {quantity} units of '{self.__name}'. New stock: {self.__quantity_in_stock}")
        else:
            print("Quantity to add must be positive.")

    def remove_stock(self, quantity):
        if quantity > 0:
            if self.__quantity_in_stock >= quantity:
                self.__quantity_in_stock -= quantity
                print(f"Removed {quantity} units of '{self.__name}'. New stock: {self.__quantity_in_stock}")
                return True
            print(f"Insufficient stock for '{self.__name}'. "
                  f"Available: {self.__quantity_in_stock}, Requested: {quantity}")
            return False
        print("Quantity to remove must be positive.")
        return False

    def display_details(self):
        return (f"ID: {self.__product_id}, Name: {self.__name}, "
                f"Price: ${self.__price:.2f}, Stock: {self.__quantity_in_stock}")

    def __str__(self):
        return self.display_details()


class Inventory:
    def __init__(self):
        self.products = {}
        print("Inventory system initialized.")

    def add_product(self, product):
        if isinstance(product, Product):
            if product.get_product_id() not in self.products:
                self.products[product.get_product_id()] = product
                print(f"Added '{product.get_name()}' to inventory.")
            else:
                print(f"Product with ID {product.get_product_id()} already exists. "
                      f"Use update_stock() to modify quantity.")
        else:
            print("Invalid product object provided.")

    def get_product_by_id(self, product_id):
        return self.products.get(product_id)

    def update_stock(self, product_id, quantity_change):
        product = self.get_product_by_id(product_id)
        if product:
            if quantity_change > 0:
                product.add_stock(quantity_change)
            elif quantity_change < 0:
                product.remove_stock(abs(quantity_change))
            else:
                print("Quantity change must be non-zero.")
        else:
            print(f"Product with ID {product_id} not found in inventory.")

    def display_inventory(self):
        print("\n--- Current Inventory ---")
        if not self.products:
            print("Inventory is empty.")
            return
        for product in self.products.values():
            print(product.display_details())
        print("-------------------------")


if __name__ == "__main__":
    store_inventory = Inventory()

    laptop = Product("LAP001", "Gaming Laptop", 1200.00, 10)
    mouse = Product("MOU002", "Wireless Mouse", 25.50, 50)
    keyboard = Product("KEY003", "Mechanical Keyboard", 75.00, 20)

    store_inventory.add_product(laptop)
    store_inventory.add_product(mouse)
    store_inventory.add_product(keyboard)

    store_inventory.display_inventory()

    print("\n--- Updating Stock ---")
    store_inventory.update_stock("LAP001", -3)      # sell 3
    store_inventory.update_stock("MOU002", 15)      # receive 15
    store_inventory.update_stock("KEY003", -25)     # too many
    store_inventory.update_stock("CAM004", 5)       # unknown product

    store_inventory.display_inventory()

    print("\n--- Getting Specific Product ---")
    retrieved_mouse = store_inventory.get_product_by_id("MOU002")
    if retrieved_mouse:
        print(f"Details for MOU002: {retrieved_mouse}")    # uses __str__

    print("\n--- Attempting Duplicate Product Add ---")
    new_laptop = Product("LAP001", "Budget Laptop", 800.00, 5)
    store_inventory.add_product(new_laptop)
