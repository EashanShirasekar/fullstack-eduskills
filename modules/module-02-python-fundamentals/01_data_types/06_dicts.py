"""Lesson 6: Dictionaries - key/value pairs"""


empty_dict = {}

user_profile = {
    "username": "johndoe",
    "email": "johndoe@example.com",
    "age": 30,
    "is_active": True,
}

product_info = {
    "name": "Laptop",
    "price": 1200.50,
    "in_stock": True,           
    "tags": ["electronics", "computer", "portable"],
}

student = {
    "name": "Alice",
    "details": {"major": "Computer Science", "gpa": 3.8},
}


print(user_profile["username"])             
print(student["details"]["major"])          

try:
    print(user_profile["city"])
except KeyError as e:
    print(f"KeyError: {e}")

print(user_profile.get("username"))         
print(user_profile.get("city"))             
print(user_profile.get("city", "Unknown"))  

print("username" in user_profile)           
print("city" in user_profile)               
user_profile["city"] = "Mumbai"             
user_profile["age"] = 31                    
print(user_profile)

del user_profile["city"]
print(user_profile)

removed_email = user_profile.pop("email")
print(f"Removed email: {removed_email}")

removed_city = user_profile.pop("city", "City not found")   
print(removed_city)

last_item = user_profile.popitem()          
print(f"popitem: {last_item}")

user_profile.clear()
print(user_profile)                         


user_profile = {"username": "johndoe", "email": "johndoe@example.com", "age": 30}

print("\nKeys:")
for key in user_profile:
    print(key)

print("\nValues:")
for value in user_profile.values():
    print(value)

print("\nKey-value pairs:")
for key, value in user_profile.items():
    print(f"{key}: {value}")


squares = {x: x**2 for x in range(1, 6)}
print(f"\n{squares}")

keys = ["a", "b", "c"]
values = [1, 2, 3]
print({k: v for k, v in zip(keys, values)})


inventory = {
    "SKU001": {"name": "Wireless Mouse", "quantity": 50, "price": 25.99},
    "SKU002": {"name": "Mechanical Keyboard", "quantity": 25, "price": 75.00},
    "SKU003": {"name": "USB-C Hub", "quantity": 100, "price": 39.95},
}

def get_product_details(sku):
    product = inventory.get(sku)
    if product:
        print(f"\nProduct: {product['name']} (SKU: {sku})")
        print(f"  Quantity in stock: {product['quantity']}")
        print(f"  Price: ${product['price']:.2f}")
    else:
        print(f"\nProduct with SKU '{sku}' not found.")

def update_stock(sku, quantity_change):
    product = inventory.get(sku)
    if product:
        product["quantity"] += quantity_change
        print(f"\nUpdated stock for {sku}. New quantity: {product['quantity']}")
        if product["quantity"] <= 0:
            print(f"  Warning: {sku} is out of stock!")
    else:
        print(f"\nProduct with SKU '{sku}' not found for stock update.")

get_product_details("SKU001")
get_product_details("SKU003")
get_product_details("SKU999")

update_stock("SKU002", -10)
update_stock("SKU001", 20)
update_stock("SKU003", -100)
update_stock("SKU003", 5)

print("\n--- Final Inventory State ---")
for sku, details in inventory.items():
    print(f"{sku}: {details}")
