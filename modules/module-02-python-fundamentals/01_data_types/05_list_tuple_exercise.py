"""Lesson 5 exercise: manipulating lists and tuples"""


favorite_languages = ["Python", "JavaScript", "Java", "C++"]   
print(f"Initial: {favorite_languages}")

favorite_languages.append("Go")
print(f"After append 'Go': {favorite_languages}")

favorite_languages.insert(0, "Rust")
print(f"After insert 'Rust' at start: {favorite_languages}")

language_to_remove = "Java"
if language_to_remove in favorite_languages:
    favorite_languages.remove(language_to_remove)
    print(f"After removing '{language_to_remove}': {favorite_languages}")
else:
    print(f"'{language_to_remove}' not found.")


birth_date_tuple = (15, 7, 2006)   
print(f"\nBirth date tuple: {birth_date_tuple}")

print("Attempting to change the day...")
try:
    birth_date_tuple[0] = 16
except TypeError as e:
    print(f"Caught expected error: {e}")

corrected_birth_date_tuple = (16,) + birth_date_tuple[1:]
print(f"Corrected tuple: {corrected_birth_date_tuple}")


print("\n--- Scenario Identification ---")
print("List is better: a shopping cart. Items are added/removed all the time.")
print("Tuple is better: fixed RGB colour (255, 0, 128). Must not change.")
print("Tuple is better: (lat, lon) as a dictionary key. Lists can't be keys.")

weather_data = {}
location_point = (34.0522, -118.2437)
weather_data[location_point] = "Sunny, 75F"
print(f"Weather for {location_point}: {weather_data[location_point]}")

try:
    weather_data[[34.0522, -118.2437]] = "Error"   
except TypeError as e:
    print(f"List as key fails: {e}")
