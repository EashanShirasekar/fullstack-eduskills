"""Lesson: importing standard-library modules (math, random)"""
import math
import random
import random as rnd
from math import sqrt, pi
from math import sqrt as square_root

print(math.sqrt(16), math.pi, math.pow(2, 3))
print(sqrt(25), pi, square_root(81))
print(random.randint(1, 10), random.random())

my_list = [1, 2, 3, 4, 5]
random.shuffle(my_list)
print(my_list)
print(rnd.randint(1, 100))

# Random greeting (idea for a FastAPI endpoint later)
def get_random_greeting():
    greetings = [
        "Hello there!",
        "Greetings and salutations!",
        "Hi! How can I help you today?",
        "Welcome!",
    ]
    return random.choice(greetings)

print(get_random_greeting())
print(get_random_greeting())

# Hands-on: roll two dice
def roll_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total_sum = die1 + die2
    return die1, die2, total_sum

roll1, roll2, total_sum = roll_dice()
print(f"\nYou rolled a {roll1} and a {roll2}.")
print(f"Total sum: {total_sum}")

total_outcomes = 6 * 6
favorable_outcomes_for_7 = 6
probability_of_7 = favorable_outcomes_for_7 / total_outcomes
print(f"Probability of rolling a 7: {probability_of_7:.4f} ({favorable_outcomes_for_7}/{total_outcomes})")
