"""Lesson 8: Choosing the right data structure + functions on data structures"""

# ===== Scenario 1: session IDs -> SET (fast add/remove/membership, unique) =====
active_sessions = set()

def login_user(session_id):
    active_sessions.add(session_id)
    print(f"Session started: {session_id}")

def logout_user(session_id):
    if session_id in active_sessions:
        active_sessions.remove(session_id)
        print(f"Session ended: {session_id}")
    else:
        print(f"Session not found: {session_id}")

def is_session_active(session_id):
    return session_id in active_sessions

login_user("sess_abc123")
login_user("sess_def456")
print(f"Is sess_abc123 active? {is_session_active('sess_abc123')}")
print(f"Is sess_xyz789 active? {is_session_active('sess_xyz789')}")
logout_user("sess_abc123")
print(f"Active after logout? {is_session_active('sess_abc123')}")
logout_user("sess_xyz789")

# ===== Scenario 2: user profile -> DICT (named fields) =====
user_profile = {
    "user_id": "u12345",
    "username": "coder_gal",
    "email": "coder.gal@example.com",
    "age": 28,
    "is_premium": True,
    "hobbies": ["coding", "reading", "hiking"],
}
print(f"\nUsername: {user_profile['username']}")
user_profile["age"] = 29
user_profile["hobbies"].append("photography")
user_profile["last_login"] = "2026-01-01 10:00:00"
print(f"Updated Age: {user_profile['age']}")
print(f"Updated Hobbies: {user_profile['hobbies']}")

# ===== Scenario 3: configuration -> NESTED DICT =====
app_config = {
    "database": {"type": "postgresql", "host": "localhost", "port": 5432},
    "api": {"base_url": "https://api.example.com/v1", "timeout_seconds": 30},
    "logging": {"level": "INFO", "file": "app.log"},
    "feature_flags": {"new_dashboard": True, "email_notifications": False},
}
print(f"\nDatabase Host: {app_config['database']['host']}")
print(f"API Timeout: {app_config['api']['timeout_seconds']} seconds")
if app_config["feature_flags"]["new_dashboard"]:
    print("New dashboard feature is enabled!")

# ===== Scenario 4: tags -> SET =====
article1_tags = {"python", "backend", "webdev", "programming", "python"}
article2_tags = {"javascript", "frontend", "webdev", "react"}
article3_tags = {"python", "data science", "machine learning"}
print(f"\nCommon tags (1 and 2): {article1_tags & article2_tags}")
print(f"All unique tags: {article1_tags | article2_tags | article3_tags}")

# ===== Hands-on: four functions =====
def filter_even_numbers(numbers_list):
    """Return a new list with only the even numbers."""
    even_numbers = []
    for number in numbers_list:
        if number % 2 == 0:
            even_numbers.append(number)
    return even_numbers

def find_longest_shortest_strings(string_list):
    """Return (longest, shortest) as a tuple."""
    if not string_list:
        return (None, None)
    longest_string = string_list[0]
    shortest_string = string_list[0]
    for s in string_list:
        if len(s) > len(longest_string):
            longest_string = s
        if len(s) < len(shortest_string):
            shortest_string = s
    return (longest_string, shortest_string)

def get_top_student(scores_dict):
    """Return the student with the highest score (first one if tied)."""
    if not scores_dict:
        return None
    top_student = None
    highest_score = -1
    for student, score in scores_dict.items():
        if score > highest_score:
            highest_score = score
            top_student = student
    return top_student

def find_common_numbers(list1, list2):
    """Return a set of numbers that appear in both lists."""
    return set(list1).intersection(set(list2))

sample_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"\nEven numbers: {filter_even_numbers(sample_numbers)}")

sample_strings = ["apple", "banana", "kiwi", "strawberry", "grape"]
longest, shortest = find_longest_shortest_strings(sample_strings)
print(f"Longest: {longest}, Shortest: {shortest}")
print(f"Empty list: {find_longest_shortest_strings([])}")

sample_scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "David": 92}
print(f"Top student: {get_top_student(sample_scores)}")   # Bob (first of the tie)
print(f"Empty dict: {get_top_student({})}")

print(f"Common numbers: {find_common_numbers([1, 2, 3, 4, 5, 6], [4, 5, 6, 7, 8, 9])}")

# Scenario for a function on a data structure: average product price
def calculate_average_product_price(inventory_list):
    if not inventory_list:
        return 0
    total_price = sum(product["price"] for product in inventory_list)
    return total_price / len(inventory_list)

products = [{"name": "Mouse", "price": 25}, {"name": "Keyboard", "price": 75}]
print(f"Average price: {calculate_average_product_price(products)}")
