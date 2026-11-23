import pandas as pd
from sklearn.pipeline import Pipeline
import sys
import json
import joblib
import os
from sklearn.ensemble import RandomForestClassifier
import math
from pathlib import Path


def is_key_present(dictionary: dict, key) -> bool:
    """
    Check if the given key is present in the dictionary.

    Parameters:
    dictionary (dict): The dictionary to search in.
    key: The key to check for in the dictionary.

    Returns:
    bool: True if the key is present, False otherwise.
    """
    # Use the 'in' operator to check if the key exists in the dictionary
    return key in dictionary

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_dict = {
        "name": "Alice",
        "age": 25,
        "city": "New York"
    }

    # Test case 1: Key is present
    print(is_key_present(test_dict, "name"))  # Expected: True

    # Test case 2: Key is not present
    print(is_key_present(test_dict, "country"))  # Expected: False

    # Test case 3: Empty dictionary
    print(is_key_present({}, "key"))  # Expected: False

    # Test case 4: Key is None
    print(is_key_present(test_dict, None))  # Expected: False

def sum_between_indices(lst: list, start: int, end: int) -> int:
    """
    Calculate the sum of the numbers in a list between the specified indices (inclusive).

    Parameters:
    lst (list): The list of numbers.
    start (int): The starting index (inclusive).
    end (int): The ending index (inclusive).

    Returns:
    int: The sum of the numbers between the indices, or 0 if the indices are invalid.
    """
    # Handle edge cases: empty list or invalid indices
    if not lst or start < 0 or end >= len(lst) or start > end:
        return 0

    # Use slicing to get the sublist and calculate the sum
    sublist = lst[start:end + 1]
    return sum(sublist)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3, 4, 5], 1, 3),  # Normal case
        ([10, 20, 30, 40], 0, 2), # Start at 0
        ([5, 10, 15], 2, 2),      # Single element
        ([], 0, 0),               # Empty list
        ([1, 2, 3], -1, 2),       # Invalid start index
        ([1, 2, 3], 1, 5),        # Invalid end index
        ([1, 2, 3], 2, 1)         # Start > end
    ]

    for lst, start, end in test_cases:
        result = sum_between_indices(lst, start, end)
        print(f"List: {lst}, Start: {start}, End: {end}")
        print(f"Sum between indices: {result}")
        print("---")

from math import comb  # comb(n, k) computes the binomial coefficient C(n, k)

def count_binary_sequences(n: int) -> int:
    """
    Count the number of binary sequences of length 2n where the sum of the first n bits
    equals the sum of the last n bits.

    Parameters:
    n (int): Half the length of the binary sequence.

    Returns:
    int: The count of valid binary sequences.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer.")
    
    total = 0
    for k in range(n + 1):  # k ranges from 0 to n
        total += comb(n, k) * comb(n, k)  # C(n, k) * C(n, k)
    
    return total

# Test cases
if __name__ == "__main__":
    print(count_binary_sequences(0))  # Output: 1
    print(count_binary_sequences(1))  # Output: 2
    print(count_binary_sequences(2))  # Output: 6
    print(count_binary_sequences(3))  # Output: 20


if __name__ == "__main__":
    pass
