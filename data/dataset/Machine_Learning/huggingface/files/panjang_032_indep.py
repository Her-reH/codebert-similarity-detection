import matplotlib.pyplot as plt
from collections import Counter
from sklearn.ensemble import RandomForestClassifier
import math
from sklearn.pipeline import Pipeline
from pathlib import Path
import sys
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import pandas as pd
import numpy as np
from sklearn.neighbors import KNeighborsClassifier


def check_first_last_char_equal(input_string: str) -> bool:
    """
    Check whether the first and last characters of a given string are equal.

    Parameters:
    input_string (str): The string to be checked.

    Returns:
    bool: True if the first and last characters are equal, False otherwise.
    """
    # Handle edge case: empty string
    if not input_string:
        return False

    # Compare the first and last characters
    return input_string[0] == input_string[-1]

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        "hello",    # False
        "level",    # True
        "a",        # True (single character)
        "",         # False (empty string)
        "abba",     # True
        "python",   # False
        "12321",    # True
    ]

    # Run tests
    for test in test_cases:
        result = check_first_last_char_equal(test)
        print(f"Input: '{test}'")
        print(f"First and last characters equal: {result}")
        print("---")

def shift_first_to_end(lst: list) -> list:
    """
    Shift the first element of a list to the end.

    Parameters:
    lst (list): The input list.

    Returns:
    list: A new list with the first element moved to the end.
          If the list is empty or has only one element, returns the original list.
    """
    # Handle edge cases: empty list or list with only one element
    if not lst or len(lst) == 1:
        return lst

    # Shift the first element to the end
    return lst[1:] + [lst[0]]

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3, 4],  # Normal case
        [],            # Empty list
        [42],          # Single element
        ["a", "b", "c"],  # List of strings
        [1],           # Single element (edge case)
        [3.14, 2.71, 1.61]  # List of floats
    ]

    for test in test_cases:
        result = shift_first_to_end(test)
        print(f"Input: {test}")
        print(f"Output: {result}")
        print("---")

from collections import Counter

def sort_counter_by_value(counter: Counter) -> list[tuple]:
    """
    Sort a Counter object by its values in descending order.

    Parameters:
    counter (Counter): A Counter object containing key-value pairs.

    Returns:
    list[tuple]: A list of tuples sorted by value in descending order.
    """
    # Use the sorted() function with a custom key to sort by value
    # The key parameter specifies that we sort by the second element of each tuple (the value)
    # reverse=True ensures the sorting is in descending order
    sorted_items = sorted(counter.items(), key=lambda item: item[1], reverse=True)
    
    return sorted_items

# Example usage
if __name__ == "__main__":
    # Test cases
    test_counter1 = Counter({'apple': 3, 'banana': 1, 'cherry': 2})
    test_counter2 = Counter({'x': 5, 'y': 5, 'z': 3})  # Test ties in values
    test_counter3 = Counter({})  # Test empty counter

    # Print results
    print("Test 1:", sort_counter_by_value(test_counter1))
    print("Test 2:", sort_counter_by_value(test_counter2))
    print("Test 3:", sort_counter_by_value(test_counter3))

def get_first_elements(sublists: list) -> list:
    """
    Extract the first element of each sublist in a given list of sublists.

    Parameters:
    sublists (list): A list containing sublists (e.g., [[1, 2], [3, 4], [5, 6]]).

    Returns:
    list: A list of the first elements from each sublist.
    """
    # Handle edge case: if the input is empty or not a list
    if not isinstance(sublists, list) or not sublists:
        return []

    # Use list comprehension to extract the first element of each sublist
    return [sublist[0] for sublist in sublists if isinstance(sublist, list) and sublist]

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [[1, 2], [3, 4], [5, 6]],  # Normal case
        [[], [7, 8], [9]],         # One empty sublist
        [],                        # Empty input
        [[10]],                    # Single sublist
        [11, [12, 13]],            # Mixed input (non-list elements)
        [[14], [], [15, 16]]       # Mixed empty and non-empty sublists
    ]

    for test in test_cases:
        result = get_first_elements(test)
        print(f"Input: {test}")
        print(f"First elements: {result}")
        print("---")


if __name__ == "__main__":
    pass
