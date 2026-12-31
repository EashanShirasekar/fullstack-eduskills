"""Lesson 7: Sets - unordered collections of UNIQUE elements"""

# ---------- Creating ----------
empty_set = set()               # {} would make an empty DICT
numbers_set = {1, 2, 3, 4, 5}
print({1, 2, 2, 3, 3, 3, 4})    # duplicates dropped
print(set([1, 2, 2, 3, 4, 4, 5]))
print(set("hello"))             # each character; order may vary
print(type({}), type(set()))

# ---------- Adding / removing ----------
colors_set = {"red", "green", "blue"}
colors_set.add("yellow")
colors_set.update(["purple", "orange"])
print(colors_set)

colors_set.remove("green")      # KeyError if missing
colors_set.discard("cyan")      # no error if missing
print(colors_set)

removed_color = colors_set.pop()    # arbitrary element
print(f"Removed: {removed_color}")

# ---------- Membership ----------
colors_set = {"red", "green", "blue"}
print("red" in colors_set)      # True
print("yellow" in colors_set)   # False

# ---------- Set operations ----------
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print(f"Union:                {set_a | set_b}   {set_a.union(set_b)}")
print(f"Intersection:         {set_a & set_b}   {set_a.intersection(set_b)}")
print(f"Difference a-b:       {set_a - set_b}   {set_a.difference(set_b)}")
print(f"Difference b-a:       {set_b - set_a}")
print(f"Symmetric difference: {set_a ^ set_b}   {set_a.symmetric_difference(set_b)}")

set_c = {1, 2}
set_d = {1, 2, 3, 4}
print(f"c subset of d?   {set_c.issubset(set_d)}")
print(f"d superset of c? {set_d.issuperset(set_c)}")
print(f"d subset of c?   {set_d.issubset(set_c)}")

# ---------- Practical: unique visitors ----------
visitors_day1 = ["userA", "userB", "userC", "userA", "userD"]
visitors_day2 = ["userC", "userD", "userE", "userF", "userC"]

unique_day1 = set(visitors_day1)
unique_day2 = set(visitors_day2)

all_unique = unique_day1.union(unique_day2)
print(f"\nTotal unique visitors: {len(all_unique)} -> {sorted(all_unique)}")

common = unique_day1.intersection(unique_day2)
print(f"Visited both days: {len(common)} -> {sorted(common)}")

day1_only = unique_day1.difference(unique_day2)
print(f"Day 1 only: {len(day1_only)} -> {sorted(day1_only)}")

one_day = unique_day1.symmetric_difference(unique_day2)
print(f"Exactly one day: {len(one_day)} -> {sorted(one_day)}")
