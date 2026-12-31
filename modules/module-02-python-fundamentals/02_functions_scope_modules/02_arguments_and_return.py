"""Lesson: arguments and return values"""
import math

# ---------- Parameters ----------
def calculate_rectangle_area(length, width):
    area = length * width
    print(f"Rectangle {length} x {width}: area = {area}")

calculate_rectangle_area(10, 5)
calculate_rectangle_area(7, 3)

# ---------- Keyword arguments ----------
def describe_pet(animal_type, pet_name):
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name}.")

describe_pet("dog", "Buddy")                            # positional
describe_pet(pet_name="Lucy", animal_type="cat")        # keyword: order doesn't matter

# ---------- Default arguments ----------
def greet_user(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet_user("Alice")
greet_user("Bob", "Good morning")

# ---------- Variable-length arguments (mentioned in lesson, no example given) ----------
def total(*numbers):                # *args -> a tuple of extra positional args
    return sum(numbers)

def show_profile(**details):        # **kwargs -> a dict of extra keyword args
    for key, value in details.items():
        print(f"  {key}: {value}")

print(total(1, 2, 3, 4))
show_profile(name="Eashan", city="Mumbai")

# ---------- Return values ----------
def calculate_rectangle_area_return(length, width):
    return length * width

my_area = calculate_rectangle_area_return(12, 6)
print(f"The calculated area is: {my_area}")
print(f"Another area: {calculate_rectangle_area_return(4, 4)}")

def no_return():
    pass

print(f"A function with no return gives: {no_return()}")   # None

# ---------- Multiple return values (a tuple) ----------
def get_rectangle_properties(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

rect_area, rect_perimeter = get_rectangle_properties(8, 4)
print(f"Area: {rect_area}, Perimeter: {rect_perimeter}")

# ---------- Hands-on: circle ----------
def calculate_circle_properties(radius):
    area = math.pi * (radius ** 2)
    circumference = 2 * math.pi * radius
    return area, circumference

circle_area, circle_circumference = calculate_circle_properties(5)
print("For a circle with radius 5:")
print(f"Area: {circle_area:.2f}")
print(f"Circumference: {circle_circumference:.2f}")
