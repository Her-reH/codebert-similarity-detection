from pathlib import Path
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pandas as pd
import joblib
from sklearn.neighbors import KNeighborsClassifier
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
import numpy as np
import sys
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression


from math import gcd
from functools import reduce

def lcm_of_array(arr: list) -> int:
    """
    Calculate the LCM (Least Common Multiple) of an array of integers.

    Parameters:
    arr (list): A list of positive integers.

    Returns:
    int: The LCM of the array elements.

    Raises:
    ValueError: If the array is empty or contains non-positive integers.
    """
    # Edge case: Check if the array is empty
    if not arr:
        raise ValueError("Array cannot be empty.")

    # Edge case: Check if all elements are positive integers
    if any(num <= 0 for num in arr):
        raise ValueError("All elements must be positive integers.")

    def lcm(a: int, b: int) -> int:
        """
        Helper function to calculate the LCM of two numbers.

        Parameters:
        a (int): First number.
        b (int): Second number.

        Returns:
        int: LCM of a and b.
        """
        return a * b // gcd(a, b)

    # Use reduce to apply the lcm function across the array
    return reduce(lcm, arr)

# Example usage
if __name__ == "__main__":
    test_cases = [
        [4, 6, 8],  # Normal case
        [1, 2, 3],  # Small numbers
        [10, 20, 30],  # Multiples of 10
        [7],  # Single element
        [2, 3, 5, 7, 11],  # Prime numbers
    ]

    for test in test_cases:
        try:
            result = lcm_of_array(test)
            print(f"Input: {test}")
            print(f"LCM: {result}")
            print("---")
        except ValueError as e:
            print(f"Input: {test}")
            print(f"Error: {e}")
            print("---")

from itertools import permutations

def print_permutations(s: str) -> None:
    """
    Print all permutations of a given string, including duplicates.

    Parameters:
    s (str): The input string for which permutations are to be generated.

    Returns:
    None: This function prints the permutations directly.
    """
    # Handle edge case: empty string
    if not s:
        print("Input string is empty.")
        return

    # Generate all permutations using itertools.permutations
    # itertools.permutations returns tuples, so we join them into strings
    perms = [''.join(p) for p in permutations(s)]

    # Remove duplicates by converting the list to a set and back to a list
    unique_perms = list(set(perms))

    # Sort the permutations for consistent output
    unique_perms.sort()

    # Print the permutations
    print(f"All permutations of '{s}':")
    for perm in unique_perms:
        print(perm)

# Example usage
if __name__ == "__main__":
    test_cases = [
        "abc",  # Normal case
        "aab",  # String with duplicates
        "",     # Empty string
        "x",    # Single character
        "112"   # Numeric characters with duplicates
    ]

    for test in test_cases:
        print_permutations(test)
        print("---")

def are_all_elements_same(lst: list) -> bool:
    """
    Check whether all elements in a list are the same.

    Parameters:
    lst (list): The list to check.

    Returns:
    bool: True if all elements are the same, False otherwise.
    """
    # Handle edge case: empty list
    if not lst:
        return True  # An empty list is considered to have all elements the same

    # Compare all elements to the first element
    first_element = lst[0]
    for element in lst:
        if element != first_element:
            return False  # Found a different element

    return True  # All elements are the same

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        [1, 1, 1],           # All elements are the same
        [2, 3, 4],           # Elements are different
        [],                  # Empty list
        ["apple", "apple"],  # All elements are the same (strings)
        [True, True, True],  # All elements are the same (booleans)
        [5],                 # Single element
        [1, 1, 2, 1],        # Elements are not all the same
    ]

    for test in test_cases:
        result = are_all_elements_same(test)
        print(f"Input: {test}")
        print(f"All elements same? {result}")
        print("---")


if __name__ == "__main__":
    pass
