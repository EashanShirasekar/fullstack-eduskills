"""End-of-lesson practice exercises 1-3 (exercise 4 is geometry.py + geometry_demo.py)"""

# 1. Function: evens + count
def evens_with_count(numbers):
    evens = [n for n in numbers if n % 2 == 0]
    return evens, len(evens)

evens, count = evens_with_count([1, 2, 3, 4, 5, 6])
print(f"Evens: {evens}, count: {count}")

# 2. Scope: without `global`, the function can't update the global
score = 0

def try_update_without_global():
    score = 100                 # creates a LOCAL variable
    return score

def update_with_global():
    global score
    score = 100

try_update_without_global()
print(f"After function without global: score = {score}")   # still 0
update_with_global()
print(f"After function with global:    score = {score}")   # 100

# 3. Lambda: uppercase all, then keep strings longer than 5 characters
words = ["python", "api", "react", "fastapi", "git"]
upper_words = list(map(lambda s: s.upper(), words))
long_words = list(filter(lambda s: len(s) > 5, upper_words))
print(f"Uppercase: {upper_words}")
print(f"Longer than 5: {long_words}")
