"""A simple module for string utility functions."""

DEFAULT_GREETING = "Hello"


def capitalize_first_letter(text):
    """Capitalizes the first letter of a string."""
    if not text:
        return ""
    return text[0].upper() + text[1:]


def reverse_string(text):
    """Reverses a given string."""
    return text[::-1]


def count_vowels(text):
    """Counts the number of vowels in a string."""
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


if __name__ == "__main__":
    # Runs ONLY when you run `python string_utils.py` directly, not on import
    print("Running string_utils.py directly for testing...")
    test_string = "example test"
    print(f"capitalize_first_letter: {capitalize_first_letter(test_string)}")
    print(f"reverse_string: {reverse_string(test_string)}")
    print(f"count_vowels: {count_vowels(test_string)}")
    print(f"Default greeting: {DEFAULT_GREETING}")
