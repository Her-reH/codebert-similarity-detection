import matplotlib.pyplot as plt
import json
from sklearn.preprocessing import StandardScaler
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys
from sklearn.ensemble import RandomForestClassifier
import os
import numpy as np


from collections import Counter

def second_most_repeated(sequence: list) -> str | None:
    """
    Find the second most repeated string in a given sequence.

    Parameters:
    sequence (list): A list of strings.

    Returns:
    str | None: The second most repeated string, or None if not found.
    """
    # Handle edge cases: empty sequence or sequence with less than 2 unique strings
    if not sequence or len(set(sequence)) < 2:
        return None

    # Use Counter to count the frequency of each string in the sequence
    frequency_counter = Counter(sequence)

    # Sort the items by frequency in descending order
    sorted_items = sorted(frequency_counter.items(), key=lambda x: x[1], reverse=True)

    # Return the second most repeated string
    return sorted_items[1][0]

# Example usage
if __name__ == "__main__":
    test_cases = [
        ["apple", "banana", "apple", "orange", "banana", "apple"],  # Normal case
        ["a", "b", "c", "a", "b"],                                 # Multiple duplicates
        ["single"],                                                # Single element
        [],                                                        # Empty sequence
        ["x", "x", "x", "x"],                                      # All elements are the same
        ["a", "b", "c", "d", "e"]                                  # No duplicates
    ]

    for test in test_cases:
        result = second_most_repeated(test)
        print(f"Input: {test}")
        print(f"Second most repeated string: {result}")
        print("---")

def triangular_prism_volume(base: float, height: float, length: float) -> float:
    """
    Calculate the volume of a triangular prism.

    Parameters:
    base (float): The base length of the triangle.
    height (float): The height of the triangle.
    length (float): The length (or depth) of the prism.

    Returns:
    float: The volume of the triangular prism.

    Raises:
    ValueError: If any of the input values are non-positive.
    """
    # Validate input values
    if base <= 0 or height <= 0 or length <= 0:
        raise ValueError("All dimensions must be positive numbers.")

    # Calculate the area of the triangular base
    triangle_area = (base * height) / 2

    # Calculate the volume of the prism
    volume = triangle_area * length

    return volume

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (3, 4, 5),  # Normal case
        (5, 12, 10),  # Another normal case
        (0, 4, 5),  # Invalid case: base is 0
        (3, -4, 5),  # Invalid case: height is negative
        (3, 4, 0),  # Invalid case: length is 0
    ]

    for test in test_cases:
        try:
            base, height, length = test
            result = triangular_prism_volume(base, height, length)
            print(f"Input: base={base}, height={height}, length={length}")
            print(f"Volume: {result}")
        except ValueError as e:
            print(f"Input: base={base}, height={height}, length={length}")
            print(f"Error: {e}")
        print("---")


if __name__ == "__main__":
    pass
