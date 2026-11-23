import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import sys
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import random
import json
from collections import Counter
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier


def sum_of_absolute_differences(arr: list) -> int:
    """
    Calculate the sum of absolute differences for all pairs in the given array.

    Parameters:
    arr (list): A list of integers.

    Returns:
    int: The sum of absolute differences for all pairs.
    """
    # Handle edge cases: empty array or array with less than 2 elements
    if not arr or len(arr) < 2:
        return 0

    total_sum = 0  # Initialize the total sum of absolute differences

    # Iterate through all unique pairs in the array
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            # Calculate the absolute difference and add it to the total sum
            total_sum += abs(arr[i] - arr[j])

    return total_sum


# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3],          # Normal case
        [],                 # Empty array
        [5],                # Single element
        [4, 4, 4],          # All elements are the same
        [-1, 0, 1],         # Negative and positive numbers
        [10, 20, 30, 40]    # Larger array
    ]

    for test in test_cases:
        result = sum_of_absolute_differences(test)
        print(f"Input: {test}")
        print(f"Sum of absolute differences: {result}")
        print("---")

def find_list_with_highest_sum(lists: list[list[int]]) -> list[int] | None:
    """
    Find the list in a list of lists whose sum of elements is the highest.

    Parameters:
    lists (list[list[int]]): A list of lists containing integers.

    Returns:
    list[int] | None: The list with the highest sum, or None if the input is empty.
    """
    # Handle edge case: empty input
    if not lists:
        return None

    # Initialize variables to track the highest sum and the corresponding list
    max_sum = float('-inf')  # Start with negative infinity to ensure any sum is larger
    max_list = None

    # Iterate through each list in the list of lists
    for lst in lists:
        # Calculate the sum of the current list
        current_sum = sum(lst)
        # Update max_sum and max_list if the current sum is greater
        if current_sum > max_sum:
            max_sum = current_sum
            max_list = lst

    return max_list

# Example usage
if __name__ == "__main__":
    test_cases = [
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],  # Normal case
        [[-1, -2, -3], [-4, -5, -6]],       # All negative numbers
        [],                                 # Empty input
        [[10]],                             # Single list
        [[1, 2], [3, 4], [1, 2]],           # Duplicate sums
        [[], [1, 2], [3, 4]]                # Empty sublist
    ]

    for test in test_cases:
        result = find_list_with_highest_sum(test)
        print(f"Input: {test}")
        print(f"List with highest sum: {result}")
        print("---")

def count_digits_and_letters(input_string: str) -> dict:
    """
    Count the number of digits and letters in a given string.

    Parameters:
    input_string (str): The string to analyze.

    Returns:
    dict: A dictionary with the counts of digits and letters.
          Example: {'digits': 3, 'letters': 5}
    """
    # Initialize counters for digits and letters
    digit_count = 0
    letter_count = 0

    # Iterate through each character in the string
    for char in input_string:
        if char.isdigit():  # Check if the character is a digit
            digit_count += 1
        elif char.isalpha():  # Check if the character is a letter
            letter_count += 1

    # Return the counts as a dictionary
    return {'digits': digit_count, 'letters': letter_count}

# Example usage
if __name__ == "__main__":
    test_strings = [
        "Hello123",  # Mixed letters and digits
        "12345",     # Only digits
        "HelloWorld",  # Only letters
        "!@#$%",     # No letters or digits
        "",          # Empty string
        "123abc456"  # Letters and digits mixed
    ]

    for test in test_strings:
        result = count_digits_and_letters(test)
        print(f"Input: '{test}'")
        print(f"Digits: {result['digits']}, Letters: {result['letters']}")
        print("---")

import re

def extract_quoted_values(text: str) -> list:
    """
    Extracts all values between quotation marks in a given string.

    Parameters:
    text (str): The input string to search for quoted values.

    Returns:
    list: A list of all values found between quotation marks.
    """
    # Use a regular expression to find all text between single or double quotes
    # The pattern matches anything between quotes, including empty strings
    quoted_values = re.findall(r'["\'](.*?)["\']', text)
    
    return quoted_values

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_strings = [
        'This is a "test" string with "quoted" values.',
        "Single 'quotes' are also supported.",
        'No quotes here.',
        'Empty "" quotes are handled.',
        'Mixed "quotes" and \'single quotes\'.',
        'Escaped \\"quotes\\" are ignored.'
    ]

    for test in test_strings:
        result = extract_quoted_values(test)
        print(f"Input: {test}")
        print(f"Quoted values: {result}")
        print("---")


if __name__ == "__main__":
    pass
