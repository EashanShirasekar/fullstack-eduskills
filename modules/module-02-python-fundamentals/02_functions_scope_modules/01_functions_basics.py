"""Lesson: defining and calling functions"""
import datetime

def say_hello():
    print("Hello, world!")
    print("Welcome to the world of functions.")

say_hello()     
say_hello()

def log_event(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")

log_event("User 'alice' logged in.")
log_event("Database connection established.")

# Hands-on: first function (hardcoded values)
def calculate_rectangle_area():
    length = 10
    width = 5
    area = length * width
    print(f"The area of the rectangle is: {area}")

calculate_rectangle_area()
