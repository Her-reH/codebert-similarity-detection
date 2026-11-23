from sklearn.pipeline import Pipeline
from pathlib import Path
import random
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import json
import sys
from collections import Counter
from sklearn.ensemble import RandomForestClassifier
import joblib
import numpy as np


def convert_tuples_to_set(*tuples):
    """
    Convert the given tuples into a single set.

    Parameters:
    *tuples: Variable number of tuples to be converted.

    Returns:
    set: A set containing all unique elements from the input tuples.
    """
    # Initialize an empty set to store unique elements
    result_set = set()

    # Iterate through each tuple provided
    for t in tuples:
        # Update the result_set with elements from the current tuple
        result_set.update(t)

    return result_set

# Example usage
if __name__ == "__main__":
    # Test cases
    test_case_1 = (1, 2, 3), (4, 5, 6), (7, 8, 9)
    test_case_2 = (1, 2, 2), (3, 3, 4), (5, 5, 5)
    test_case_3 = (), (1,), (2, 3)
    test_case_4 = ()

    # Run tests
    print("Test Case 1:", convert_tuples_to_set(*test_case_1))  # Expected: {1, 2, 3, 4, 5, 6, 7, 8, 9}
    print("Test Case 2:", convert_tuples_to_set(*test_case_2))  # Expected: {1, 2, 3, 4, 5}
    print("Test Case 3:", convert_tuples_to_set(*test_case_3))  # Expected: {1, 2, 3}
    print("Test Case 4:", convert_tuples_to_set(*test_case_4))  # Expected: set()

def count_valid_sequences(values, n):
    """
    Count the number of sequences of length `n` generated from `values`
    where all prefix sums are non-negative.

    Parameters:
    values (list): List of integers to generate sequences from.
    n (int): Length of the sequences to generate.

    Returns:
    int: Number of valid sequences.
    """
    def backtrack(sequence, prefix_sum):
        # Base case: if the sequence reaches length `n`, check if it's valid
        if len(sequence) == n:
            return 1 if all(prefix_sum >= 0 for prefix_sum in prefix_sum) else 0
        
        count = 0
        for value in values:
            # Append the current value to the sequence
            new_sequence = sequence + [value]
            # Compute the new prefix sum
            new_prefix_sum = prefix_sum + [prefix_sum[-1] + value] if prefix_sum else [value]
            # Recurse to build the rest of the sequence
            count += backtrack(new_sequence, new_prefix_sum)
        return count

    # Start with an empty sequence and no prefix sums
    return backtrack([], [])

# Example usage
if __name__ == "__main__":
    values = [1, -1, 2]
    n = 3
    result = count_valid_sequences(values, n)
    print(f"Number of valid sequences: {result}")

import math

def find_third_side(side1: float, side2: float, is_hypotenuse: bool) -> float | None:
    """
    Calculate the third side of a right-angled triangle given two sides and whether one of them is the hypotenuse.

    Parameters:
    side1 (float): The length of the first side.
    side2 (float): The length of the second side.
    is_hypotenuse (bool): True if one of the sides is the hypotenuse, False otherwise.

    Returns:
    float | None: The length of the third side, or None if the inputs are invalid.
    """
    # Validate inputs: sides must be positive numbers
    if side1 <= 0 or side2 <= 0:
        print("Error: Side lengths must be positive numbers.")
        return None

    if is_hypotenuse:
        # If one of the sides is the hypotenuse, use the Pythagorean theorem to find the other side
        # The hypotenuse is the longest side, so ensure side1 is the hypotenuse
        if side1 < side2:
            print("Error: The hypotenuse must be the longest side.")
            return None
        third_side = math.sqrt(side1**2 - side2**2)
    else:
        # If neither side is the hypotenuse, calculate the hypotenuse
        third_side = math.sqrt(side1**2 + side2**2)

    return third_side

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (3, 4, False),  # Right-angled triangle with sides 3 and 4, find hypotenuse
        (5, 3, True),   # Right-angled triangle with hypotenuse 5 and side 3, find the other side
        (0, 4, False),  # Invalid input: side1 is 0
        (5, 12, False), # Right-angled triangle with sides 5 and 12, find hypotenuse
        (13, 5, True),  # Right-angled triangle with hypotenuse 13 and side 5, find the other side
        (5, 13, True),  # Right-angled triangle with hypotenuse 13 and side 5, find the other side
    ]

    for side1, side2, is_hypotenuse in test_cases:
        result = find_third_side(side1, side2, is_hypotenuse)
        print(f"Input: side1={side1}, side2={side2}, is_hypotenuse={is_hypotenuse}")
        print(f"Third side: {result}")
        print("---")

def count_lists(input_data):
    """
    Count the number of lists in a given collection of data.

    Parameters:
    input_data (list): A collection of data that may contain lists.

    Returns:
    int: The number of lists in the input data.
    """
    # Initialize a counter for lists
    list_count = 0

    # Iterate through each element in the input data
    for element in input_data:
        # Check if the element is a list
        if isinstance(element, list):
            list_count += 1  # Increment the counter if it's a list

    return list_count


# Test cases
if __name__ == "__main__":
    # Test case 1: Normal case with multiple lists
    test1 = [[1, 2], [3, 4], [5, 6]]
    print(f"Test 1: {test1} -> Lists found: {count_lists(test1)}")  # Expected: 3

    # Test case 2: Empty input
    test2 = []
    print(f"Test 2: {test2} -> Lists found: {count_lists(test2)}")  # Expected: 0

    # Test case 3: Input with no lists
    test3 = [1, 2, 3, 4]
    print(f"Test 3: {test3} -> Lists found: {count_lists(test3)}")  # Expected: 0

    # Test case 4: Input with mixed types
    test4 = [1, [2, 3], "hello", [4, 5]]
    print(f"Test 4: {test4} -> Lists found: {count_lists(test4)}")  # Expected: 2

    # Test case 5: Nested lists
    test5 = [[1, 2], [3, [4, 5]], [6, 7]]
    print(f"Test 5: {test5} -> Lists found: {count_lists(test5)}")  # Expected: 3


if __name__ == "__main__":
    pass
