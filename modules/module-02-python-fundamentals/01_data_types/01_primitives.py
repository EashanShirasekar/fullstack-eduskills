"""Lesson 1: Primitive data types - int, float, str, bool"""


user_id = 101
item_count = 5
negative_number = -25
zero_value = 0

sum_result = user_id + item_count
product_result = item_count * 3

print(f"User ID: {user_id}")
print(f"Item Count: {item_count}")
print(f"Sum: {sum_result}")
print(f"Product: {product_result}")


very_large_number = 10**1000
print(f"10**1000 has {len(str(very_large_number))} digits")


price = 19.99
pi_approximation = 3.14159
measurement = 10.5

whole_number = 10
float_from_int = float(whole_number)
total_cost = price * 2

print(f"\nPrice: {price}")
print(f"Float from Integer: {float_from_int}")
print(f"Total Cost: {total_cost}")


print(0.1 + 0.2)  


from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2"))  


name = "Alice"
message = "Hello, world!"
multi_line_string = """
This is a multi-line
string example.
"""

greeting = "Hello, " + name + "!"
formatted_greeting = f"Hello, {name}! Welcome."

first_char = name[0]    # 'A'
substring = name[1:3]   # 'li'
uppercase_name = name.upper()
lowercase_message = message.lower()

print(f"\nName: {name}")
print(f"Greeting: {greeting}")
print(f"Formatted Greeting: {formatted_greeting}")
print(f"First Character: {first_char}")
print(f"Substring: {substring}")
print(f"Uppercase Name: {uppercase_name}")
print(f"Lowercase Message: {lowercase_message}")
print(multi_line_string)


is_active = True
is_logged_in = False

user_count = 10
threshold = 5
user_count_greater_than_threshold = user_count > threshold

can_access_admin = is_logged_in and is_active   # False
can_view_profile = is_logged_in or is_active    # True
not_is_active = not is_active                   # False

print(f"Is Active: {is_active}")
print(f"User count > threshold: {user_count_greater_than_threshold}")
print(f"Can access admin: {can_access_admin}")
print(f"Can view profile: {can_view_profile}")
print(f"Not is active: {not_is_active}")


if 0:
    print("This will not print")
if "Hello":
    print("This will print")
