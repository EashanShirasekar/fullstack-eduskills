"""Lesson 3: Lists - indexing, slicing, modifying, operations"""


empty_list = []
numbers = [1, 2, 3, 4, 5]
fruits = ["apple", "banana", "cherry"]
mixed_list = [1, "hello", 3.14, True]
matrix = [[1, 2], [3, 4]]


fruits = ["apple", "banana", "cherry", "date"]
print(fruits[0])    
print(fruits[2])    
print(fruits[-1])   


numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[2:5])     
print(numbers[:3])      
print(numbers[7:])     
print(numbers[::2])     
print(numbers[::-1])    


fruits = ["apple", "banana", "cherry"]
fruits[1] = "blueberry"
print(fruits)

fruits.append("date")
print(fruits)

fruits.insert(1, "avocado")
print(fruits)

fruits.remove("cherry")             
print(fruits)

removed_item = fruits.pop()         
print(fruits, f"| removed: {removed_item}")

removed_at_index = fruits.pop(0)    
print(fruits, f"| removed: {removed_at_index}")

fruits.clear()
print(fruits)                       

list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined_list = list1 + list2
print(combined_list)                
print(list1 * 3)                    
print(len(combined_list))           
print(3 in list1)                   
print(7 in combined_list)           


active_sessions = []

def start_session(user_id):
    session_id = f"session_{user_id}"
    if session_id not in active_sessions:
        active_sessions.append(session_id)
        print(f"Session started: {session_id}")
    else:
        print(f"Session already active for {user_id}")

def end_session(session_id):
    if session_id in active_sessions:
        active_sessions.remove(session_id)
        print(f"Session ended: {session_id}")
    else:
        print(f"Session not found: {session_id}")

print()
start_session("user123")
start_session("user456")
start_session("user123")            
print(f"Current active sessions: {active_sessions}")
end_session("session_user456")
end_session("non_existent_session")
print(f"Final active sessions: {active_sessions}")
