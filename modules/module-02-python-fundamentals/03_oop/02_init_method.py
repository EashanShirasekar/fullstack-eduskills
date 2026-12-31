"""Lesson: the __init__ method (constructor), default values"""


class Car:
    def __init__(self, make, model, year, color="black"):
        self.make = make
        self.model = model
        self.year = year
        self.color = color          # default value
        print(f"A {self.color} {self.year} {self.make} {self.model} has been created.")


my_car = Car("Toyota", "Camry", 2023, "red")
your_car = Car("Honda", "Civic", 2022)      # uses default colour

print(f"My car's color: {my_car.color}")
print(f"Your car's color: {your_car.color}")
