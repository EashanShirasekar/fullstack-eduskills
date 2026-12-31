"""Lesson: encapsulation - hiding data behind methods"""


class BankAccount:
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number    # public
        self.__balance = initial_balance        # "private" (name-mangled)
        print(f"Account {self.account_number} created with balance: ${self.__balance:.2f}")

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount:.2f}. New balance: ${self.__balance:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if self.__balance >= amount:
                self.__balance -= amount
                print(f"Withdrew ${amount:.2f}. New balance: ${self.__balance:.2f}")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")

    def get_balance(self):                      # getter
        return self.__balance

    def _internal_check_balance(self):          # single underscore = "protected" by convention
        print(f"Internal check: balance is ${self.__balance:.2f}")


my_account = BankAccount("123456789", 1000.00)
print(f"Account Number: {my_account.account_number}")
my_account.deposit(500.00)
my_account.withdraw(200.00)
my_account.withdraw(99999)
print(f"Current Balance: ${my_account.get_balance():.2f}")

# Direct access to the private attribute fails
try:
    print(my_account.__balance)
except AttributeError as e:
    print(f"AttributeError: {e}")

# Python renamed it to _ClassName__attribute (name mangling). Works, but never do this.
print(f"Via mangled name: {my_account._BankAccount__balance}")

my_account._internal_check_balance()
