"""Uses our custom module string_utils (run: python main_app.py)"""
import string_utils
from string_utils import reverse_string, count_vowels
import string_utils as su

my_string = "python programming is fun"

print(f"Original: {my_string}")
print(f"Capitalized: {string_utils.capitalize_first_letter(my_string)}")
print(f"Reversed: {reverse_string(my_string)}")
print(f"Vowel count: {count_vowels(my_string)}")
print(f"Using alias: {su.capitalize_first_letter('hello')}")
print(f"Default greeting from module: {string_utils.DEFAULT_GREETING}")

print("\n--- Module Docstring ---")
print(string_utils.__doc__)

print("\n--- Function Docstrings ---")
print(f"capitalize_first_letter: {string_utils.capitalize_first_letter.__doc__}")
