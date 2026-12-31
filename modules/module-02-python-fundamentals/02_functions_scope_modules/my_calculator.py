"""Uses our custom module calculator_ops (run: python my_calculator.py)"""
import calculator_ops

num1 = 25
num2 = 5
num3 = 0

print("--- Performing Calculations ---")
print(f"{num1} + {num2} = {calculator_ops.add(num1, num2)}")
print(f"{num1} - {num2} = {calculator_ops.subtract(num1, num2)}")
print(f"{num1} * {num2} = {calculator_ops.multiply(num1, num2)}")
print(f"{num1} / {num2} = {calculator_ops.divide(num1, num2)}")
print(f"{num1} / {num3} = {calculator_ops.divide(num1, num3)}")
