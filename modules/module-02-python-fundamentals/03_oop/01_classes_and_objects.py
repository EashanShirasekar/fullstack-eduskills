"""Lesson: classes, objects, attributes, methods"""

# A class with nothing in it yet (pass = placeholder)
class EmptyDog:
    pass

my_dog = EmptyDog()
your_dog = EmptyDog()
print(type(my_dog), type(your_dog))
print(my_dog is your_dog)       # two separate objects


class Dog:
    def __init__(self, name, breed, age):
        self.name = name
        self.breed = breed
        self.age = age
        print(f"A new dog named {self.name} has been created!")

    def bark(self):
        return f"{self.name} says Woof!"

    def describe(self):
        return f"{self.name} is a {self.age}-year-old {self.breed}."

    def celebrate_birthday(self):
        self.age += 1
        print(f"Happy Birthday, {self.name}! You are now {self.age} years old.")


my_dog = Dog("Buddy", "Golden Retriever", 3)
your_dog = Dog("Lucy", "Beagle", 5)

print(f"My dog's name is: {my_dog.name}")
print(f"Your dog's breed is: {your_dog.breed}")
print(my_dog.bark())
print(your_dog.describe())

my_dog.celebrate_birthday()
print(my_dog.describe())
