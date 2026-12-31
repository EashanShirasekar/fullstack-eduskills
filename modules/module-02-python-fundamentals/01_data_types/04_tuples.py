"""Lesson 4: Tuples - immutable ordered sequences"""


empty_tuple = ()
coordinates = (10, 20)
colors = ("red", "green", "blue")
person = ("Alice", 30, "New York")

single_item_tuple = (42,)       
not_a_tuple = (42)             
print(type(single_item_tuple), type(not_a_tuple))

optional_parentheses = 1, 2, 3  
print(optional_parentheses)


colors = ("red", "green", "blue", "yellow")
print(colors[0])       
print(colors[1:3])      
print(colors[-1])       


person = ("Alice", 30, "New York")
try:
    person[0] = "Bob"
except TypeError as e:
    print(f"TypeError: {e}")
new_person = ("Bob", 30, "New York")
print(f"Original: {person}")
print(f"New:      {new_person}")


tuple1 = (1, 2)
tuple2 = (3, 4)
combined_tuple = tuple1 + tuple2
print(tuple1 * 3)               
print(len(combined_tuple))      
print(3 in tuple1)              
print(4 in combined_tuple)      


name, age, city = person
print(f"Name: {name}, Age: {age}, City: {city}")

a = 5
b = 10
a, b = b, a                    
print(f"a: {a}, b: {b}")


locations = [
    (34.0522, -118.2437),   
    (40.7128, -74.0060),    
    (48.8566, 2.3522),      
]

def get_location_info(location_tuple):
    latitude, longitude = location_tuple
    print(f"Latitude: {latitude}, Longitude: {longitude}")

for loc in locations:
    get_location_info(loc)

locations[0] = (35.0, -119.0)   
print(f"Updated locations: {locations}")
