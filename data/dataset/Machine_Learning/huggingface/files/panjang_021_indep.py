import math
from pathlib import Path
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import numpy as np
from collections import Counter
import random


def find_nested_elements(nested_list, target_list):
    """
    Find elements in a nested list that are present in another target list.

    Parameters:
    nested_list (list): A nested list of elements (can contain lists or other data types).
    target_list (list): A list of elements to check for presence in the nested list.

    Returns:
    list: A list of elements from the nested list that are present in the target list.
    """
    result = []  # Initialize an empty list to store matching elements

    # Helper function to recursively traverse the nested list
    def traverse(element):
        # If the element is a list, recursively traverse it
        if isinstance(element, list):
            for item in element:
                traverse(item)
        # If the element is in the target list and not already in the result, add it
        elif element in target_list and element not in result:
            result.append(element)

    # Start traversing the nested list
    traverse(nested_list)
    return result


# Example usage
if __name__ == "__main__":
    # Test cases
    nested_list = [1, [2, 3], [4, [5, 6]], 7, [8, [9, 10]]]
    target_list = [3, 6, 9, 12]

    # Find elements in the nested list that are present in the target list
    matches = find_nested_elements(nested_list, target_list)
    print(f"Matching elements: {matches}")

def extract_strings_of_size(strings: list[str], size: int) -> list[str]:
    """
    Extracts strings of a specified size from a given list of strings.

    Parameters:
    strings (list[str]): The list of strings to filter.
    size (int): The desired size of the strings to extract.

    Returns:
    list[str]: A list of strings that match the specified size.
    """
    # Edge case: If the input list is empty, return an empty list
    if not strings:
        return []

    # Use list comprehension to filter strings of the specified size
    result = [s for s in strings if len(s) == size]

    return result


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_strings = ["apple", "banana", "kiwi", "grape", "pear", "melon"]
    test_size = 5

    # Call the function
    result = extract_strings_of_size(test_strings, test_size)

    # Print the result
    print(f"Original list: {test_strings}")
    print(f"Strings of size {test_size}: {result}")

def remove_odd_index_chars(input_string: str) -> str:
    """
    Removes characters with odd index values from a given string.

    Parameters:
    input_string (str): The input string from which to remove characters.

    Returns:
    str: A new string with characters at odd indices removed.
    """
    # Use list comprehension to filter out characters at odd indices
    # Enumerate is used to get both the index and the character
    # We keep characters where the index is even (i.e., index % 2 == 0)
    result = ''.join([char for index, char in enumerate(input_string) if index % 2 == 0])
    
    return result

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        "abcdef",       # Normal case
        "hello",        # Odd-length string
        "python",       # Even-length string
        "",             # Empty string
        "a",            # Single character
        "1234567890"    # String with numbers
    ]

    for test in test_cases:
        print(f"Input: '{test}'")
        print(f"Output: '{remove_odd_index_chars(test)}'")
        print("---")

def has_decreasing_trend(sequence: list) -> bool:
    """
    Check whether a sequence of numbers has a decreasing trend.

    A sequence has a decreasing trend if each number is less than or equal to the previous number.

    Parameters:
    sequence (list): A list of numbers (integers or floats).

    Returns:
    bool: True if the sequence has a decreasing trend, False otherwise.
    """
    # Handle edge cases: empty sequence or sequence with only one element
    if not sequence or len(sequence) == 1:
        return False  # No trend can be determined

    # Iterate through the sequence and check if each element is <= the previous one
    for i in range(1, len(sequence)):
        if sequence[i] > sequence[i - 1]:
            return False  # If any element is greater than the previous, it's not decreasing

    return True  # If all elements satisfy the condition, it's decreasing

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [5, 4, 3, 2, 1],  # Decreasing trend
        [1, 2, 3, 4, 5],  # Increasing trend
        [1, 1, 1, 1],     # Constant sequence
        [],               # Empty sequence
        [42],             # Single element
        [10, 8, 8, 5, 3], # Decreasing with duplicates
        [3, 5, 2, 1]      # Not strictly decreasing
    ]

    for test in test_cases:
        result = has_decreasing_trend(test)
        print(f"Sequence: {test}")
        print(f"Has decreasing trend: {result}")
        print("---")

import re

def is_ending_alphanumeric(input_string: str) -> bool:
    """
    Check whether the given string ends with only alphanumeric characters using regex.

    Parameters:
    input_string (str): The string to be checked.

    Returns:
    bool: True if the string ends with alphanumeric characters, False otherwise.
    """
    # Define a regex pattern to match alphanumeric characters at the end of the string
    # ^.*[a-zA-Z0-9]$ means:
    # ^ - Start of the string
    # .* - Any number of characters (including none)
    # [a-zA-Z0-9] - An alphanumeric character (letter or digit)
    # $ - End of the string
    pattern = r'^.*[a-zA-Z0-9]$'

    # Use re.match to check if the entire string matches the pattern
    if re.match(pattern, input_string):
        return True
    else:
        return False

# Test cases to verify the function
if __name__ == "__main__":
    test_cases = [
        "Hello123",  # Ends with alphanumeric
        "Python!",   # Ends with non-alphanumeric
        "12345",     # Ends with digits
        "abc@",      # Ends with non-alphanumeric
        " ",         # Ends with space (non-alphanumeric)
        "",          # Empty string
        "a",         # Single alphanumeric character
        "@"          # Single non-alphanumeric character
    ]

    for test in test_cases:
        result = is_ending_alphanumeric(test)
        print(f"Input: '{test}'")
        print(f"Ends with alphanumeric: {result}")
        print("---")


if __name__ == "__main__":
    pass
