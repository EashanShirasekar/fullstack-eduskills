"""Lesson: inheritance, super(), method overriding"""


class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        print(f"An animal named {self.name} ({self.species}) has been created.")

    def speak(self):
        return "Some generic animal sound"

    def move(self):
        return f"{self.name} is moving."


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, species="Dog")   # run the parent's __init__
        self.breed = breed
        print(f"It's a {self.breed}.")

    def speak(self):                            # override
        return f"{self.name} says Woof!"

    def fetch(self):                            # new method
        return f"{self.name} is fetching the ball!"


class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name, species="Cat")
        self.color = color
        print(f"It's a {self.color} cat.")

    def speak(self):
        return f"{self.name} says Meow!"

    def purr(self):
        return f"{self.name} is purring contentedly."


my_dog = Dog("Buddy", "Golden Retriever")
my_cat = Cat("Whiskers", "tabby")

print(f"My dog's name: {my_dog.name}")
print(my_dog.move())                # inherited
print(f"My cat's species: {my_cat.species}")
print(my_cat.move())                # inherited
print(my_dog.speak())               # overridden
print(my_cat.speak())
print(my_dog.fetch())               # subclass-only
print(my_cat.purr())

try:
    print(my_dog.purr())
except AttributeError as e:
    print(f"AttributeError: {e}")

print(isinstance(my_dog, Dog), isinstance(my_dog, Animal), isinstance(my_dog, Cat))
