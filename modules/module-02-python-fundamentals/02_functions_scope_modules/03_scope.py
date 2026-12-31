"""Lesson: variable scope (LEGB)"""

# ---------- Local ----------
def my_function():
    local_variable = "I am local to my_function"
    print(local_variable)

my_function()
try:
    print(local_variable)
except NameError as e:
    print(f"NameError: {e}")

# ---------- Global (read) ----------
global_variable = "I am a global variable"

def another_function():
    print(global_variable)

another_function()

# ---------- Modifying a global needs `global` ----------
counter = 0

def increment_counter():
    global counter
    counter = counter + 1
    print(f"Inside function: {counter}")

print(f"Before: {counter}")
increment_counter()
print(f"After: {counter}")

counter2 = 0

def broken_increment():
    counter2 = 5                    # no `global`: this makes a NEW local variable
    print(f"Inside (local): {counter2}")

broken_increment()
print(f"Global counter2 is still {counter2}")

# ---------- LEGB ----------
x = "global x"

def outer_function():
    x = "enclosing x"

    def inner_function():
        x = "local x"
        print(f"Inside inner_function: {x}")

    inner_function()
    print(f"Inside outer_function: {x}")

outer_function()
print(f"Outside functions: {x}")

# ---------- Extra: nonlocal (modifies the ENCLOSING variable) ----------
def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

c = make_counter()
print(c(), c(), c())    # 1 2 3

# ---------- Hands-on: exploring scope ----------
app_name = "My Awesome App"

def display_app_info():
    version = "1.0"
    print(f"App Name (Global): {app_name}")
    print(f"Version (Local): {version}")

print("\n--- Displaying App Info ---")
display_app_info()

try:
    print(f"Accessing version outside: {version}")
except NameError as e:
    print(f"Error accessing version outside: {e}")

print("\n--- Updating App Name ---")

def update_app_name(new_name):
    global app_name
    app_name = new_name
    print(f"App name updated inside function to: {app_name}")

print(f"App name before update: {app_name}")
update_app_name("Supercharged App")
print(f"App name after update: {app_name}")
