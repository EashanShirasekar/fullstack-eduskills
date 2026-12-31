"""Lesson 2: Mutable vs immutable - use id() to see whether a NEW object is made"""

print("=== IMMUTABLE ===")
x = 10
print(f"x = {x}, id = {id(x)}")
x = x + 5                       
print(f"x = {x}, id = {id(x)}   <- different id")

my_string = "hello"
print(f"\nstring = {my_string}, id = {id(my_string)}")
my_string = my_string.upper()  
print(f"string = {my_string}, id = {id(my_string)}   <- different id")

my_tuple = (1, 2, 3)
print(f"\ntuple = {my_tuple}, id = {id(my_tuple)}")
try:
    my_tuple[0] = 10
except TypeError as e:
    print(f"TypeError: {e}")
new_tuple = my_tuple + (4,)
print(f"new tuple = {new_tuple}, id = {id(new_tuple)}   <- different id")

print("\n=== MUTABLE ===")
my_list = [1, 2, 3]
print(f"list = {my_list}, id = {id(my_list)}")
my_list.append(4)              
print(f"after append: {my_list}, id = {id(my_list)}   <- same id")
my_list[0] = 10
print(f"after change: {my_list}, id = {id(my_list)}   <- same id")

my_dict = {"a": 1, "b": 2}
print(f"\ndict = {my_dict}, id = {id(my_dict)}")
my_dict["c"] = 3
my_dict["a"] = 100
print(f"after changes: {my_dict}, id = {id(my_dict)}   <- same id")

print("\n=== TWO NAMES, ONE OBJECT ===")
list1 = [1, 2]
list2 = list1                   
list2.append(3)
print(f"list1 = {list1}")       
print(f"list2 = {list2}")
print(f"Same object? {list1 is list2}")

list3 = list1.copy()            
list3.append(99)
print(f"list1 after changing the copy: {list1}")

str1 = "hello"
str2 = str1
str2 = str2.upper()            
print(f"\nstr1 = {str1}, str2 = {str2}")
