"""Lesson: polymorphism - same method name, different behaviour"""


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Generic animal sound"


class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"


class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"


buddy = Dog("Buddy")
whiskers = Cat("Whiskers")
generic_animal = Animal("Creature")

for animal in [buddy, whiskers, generic_animal]:
    print(f"{animal.name} says: {animal.speak()}")


# ---------- Duck typing: no shared parent needed ----------
class Robot:
    def speak(self):
        return "Beep boop"

for thing in [buddy, Robot()]:
    print(thing.speak())


# ---------- Operator overloading ----------
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):           # makes + work
        return Money(self.amount + other.amount)

    def __str__(self):
        return f"Rs {self.amount}"

print(Money(100) + Money(250))


# ---------- Real-world shape: payments ----------
class PaymentMethod:
    def process_payment(self, amount):
        raise NotImplementedError

class CreditCard(PaymentMethod):
    def process_payment(self, amount):
        return f"Charged {amount} to credit card"

class UPI(PaymentMethod):
    def process_payment(self, amount):
        return f"Paid {amount} via UPI"

for method in [CreditCard(), UPI()]:
    print(method.process_payment(500))
