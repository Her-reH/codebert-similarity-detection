from sklearn.pipeline import Pipeline
import random
from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from collections import Counter
import os
import matplotlib.pyplot as plt
from pathlib import Path
import json
import math
from sklearn.neighbors import KNeighborsClassifier


def first_repeated_word(s: str) -> str | None:
    """
    Find the first repeated word in a given string.

    Parameters:
    s (str): The input string to search for repeated words.

    Returns:
    str | None: The first repeated word, or None if no repeated words are found.
    """
    # Handle edge case: empty string
    if not s:
        return None

    # Split the string into words (assuming words are separated by whitespace)
    words = s.split()

    # Use a set to track seen words for O(1) lookup
    seen = set()

    # Iterate through the words
    for word in words:
        # If the word is already in the set, it's the first repeated word
        if word in seen:
            return word
        # Otherwise, add it to the set
        seen.add(word)

    # If no repeated word is found, return None
    return None

# Example usage
if __name__ == "__main__":
    test_cases = [
        "hello world hello",  # Normal case
        "this is a test",     # No repeated words
        "",                   # Empty string
        "word",               # Single word
        "repeat repeat",      # Immediate repetition
        "one two three two one",  # Repeated word in the middle
        "  multiple   spaces  "   # Multiple spaces
    ]

    for test in test_cases:
        result = first_repeated_word(test)
        print(f"Input: '{test}'")
        print(f"First repeated word: '{result}'")
        print("---")

def count_uppercase_chars(input_string: str) -> int:
    """
    Count the number of uppercase characters in a given string.

    Parameters:
    input_string (str): The string to analyze.

    Returns:
    int: The count of uppercase characters in the string.
    """
    # Initialize a counter for uppercase characters
    uppercase_count = 0

    # Iterate through each character in the string
    for char in input_string:
        # Check if the character is uppercase using the isupper() method
        if char.isupper():
            uppercase_count += 1  # Increment the counter if the character is uppercase

    return uppercase_count


# Example usage and testing
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        "Hello World",  # Mixed case
        "PYTHON",       # All uppercase
        "lowercase",    # No uppercase
        "123!@#ABC",    # Uppercase with numbers and symbols
        "",             # Empty string
        "   ",          # Whitespace only
        "A",            # Single uppercase character
        "a",            # Single lowercase character
    ]

    for test in test_cases:
        result = count_uppercase_chars(test)
        print(f"Input: '{test}'")
        print(f"Uppercase count: {result}")
        print("---")

def remove_char(input_string: str, char_to_remove: str) -> str:
    """
    Remove all occurrences of a specified character from a given string.

    Parameters:
    input_string (str): The original string from which characters will be removed.
    char_to_remove (str): The character to remove from the string.

    Returns:
    str: The modified string with all occurrences of the specified character removed.
    """
    # Edge case: If the input string is empty, return it as is
    if not input_string:
        return input_string

    # Edge case: If the character to remove is not a single character, raise an error
    if len(char_to_remove) != 1:
        raise ValueError("The character to remove must be a single character.")

    # Use string's replace method to remove all occurrences of the character
    result = input_string.replace(char_to_remove, "")

    return result


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("hello world", "l"),  # Normal case
        ("python programming", "p"),  # Multiple occurrences
        ("abcde", "z"),  # Character not in the string
        ("", "a"),  # Empty string
        ("aaaaa", "a"),  # All characters are the same
        ("12345", "1"),  # Numeric characters
    ]

    for test in test_cases:
        input_str, char = test
        try:
            result = remove_char(input_str, char)
            print(f"Input: '{input_str}', Remove: '{char}' -> Result: '{result}'")
        except ValueError as e:
            print(f"Input: '{input_str}', Remove: '{char}' -> Error: {e}")

def is_woodball(number):
    """
    Check if the given number is a woodball number.
    
    A woodball number is defined as:
    1. A positive integer.
    2. The sum of its digits is an even number.
    3. The number itself is even.
    
    Parameters:
    number (int): The number to check.
    
    Returns:
    bool: True if the number is a woodball number, False otherwise.
    """
    
    # Step 1: Check if the number is positive
    if number <= 0:
        return False
    
    # Step 2: Calculate the sum of the digits
    digit_sum = sum(int(digit) for digit in str(number))
    
    # Step 3: Check if the sum of the digits is even
    if digit_sum % 2 != 0:
        return False
    
    # Step 4: Check if the number itself is even
    if number % 2 != 0:
        return False
    
    # If all conditions are met, the number is a woodball number
    return True

def main():
    # Test cases to validate the function
    test_numbers = [24, 18, 33, 42, 10, -4, 0]
    
    for num in test_numbers:
        result = is_woodball(num)
        print(f"{num} is a woodball number: {result}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
