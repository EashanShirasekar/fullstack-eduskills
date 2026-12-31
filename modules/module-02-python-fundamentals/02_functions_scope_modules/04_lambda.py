"""Lesson: lambda (anonymous) functions with map, filter, sorted"""

add_ten = lambda x: x + 10
print(add_ten(5), add_ten(20))

multiply = lambda x, y: x * y
print(multiply(4, 6), multiply(10, 2))

numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x**2, numbers))
print(squared_numbers)

def square(x):
    return x**2
print(list(map(square, numbers)))       # same thing with def

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list(filter(lambda x: x % 2 == 0, numbers)))

people = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]
print(sorted(people, key=lambda person: person[1]))   # by age
print(sorted(people, key=lambda person: person[0]))   # by name

# Data pipeline
data = [10, -5, 20, 0, -15, 30]
positive_data = list(filter(lambda x: x >= 0, data))
squared_positive_data = list(map(lambda x: x**2, positive_data))
sorted_squared_positive_data = sorted(squared_positive_data)
print(f"Original data: {data}")
print(f"Processed data: {sorted_squared_positive_data}")

# Hands-on: products
products = [
    {"name": "Laptop", "price": 1200, "stock": 15},
    {"name": "Mouse", "price": 25, "stock": 50},
    {"name": "Keyboard", "price": 75, "stock": 0},
    {"name": "Monitor", "price": 300, "stock": 10},
    {"name": "Webcam", "price": 50, "stock": 25},
]

print("\nOriginal Products:")
for p in products:
    print(p)

sorted_by_price = sorted(products, key=lambda product: product["price"])
print("\nProducts sorted by price:")
for p in sorted_by_price:
    print(p)

products_in_stock = list(filter(lambda product: product["stock"] > 0, products))
print("\nProducts currently in stock:")
for p in products_in_stock:
    print(p)

product_names_in_stock = list(map(lambda product: product["name"], products_in_stock))
print("\nNames of products in stock:")
print(product_names_in_stock)
