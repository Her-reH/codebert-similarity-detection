import json
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import math
from sklearn.pipeline import Pipeline
import numpy as np


def find_min_k_records(tuple_list: list[tuple], k: int) -> list[tuple]:
    """
    Find the minimum k records from a list of tuples based on the first element of each tuple.

    Parameters:
    tuple_list (list[tuple]): A list of tuples where the first element is the key for comparison.
    k (int): The number of minimum records to retrieve.

    Returns:
    list[tuple]: A list of the k minimum records.

    Raises:
    ValueError: If k is invalid (e.g., negative or larger than the list size).
    """
    # Edge case: Handle invalid k values
    if k <= 0:
        raise ValueError("k must be a positive integer.")
    if k > len(tuple_list):
        raise ValueError("k cannot be larger than the number of records in the list.")

    # Sort the list of tuples based on the first element of each tuple
    sorted_list = sorted(tuple_list, key=lambda x: x[0])

    # Return the first k records from the sorted list
    return sorted_list[:k]


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([(3, 'apple'), (1, 'banana'), (2, 'cherry')], 2),  # Normal case
        ([(5, 'dog'), (3, 'cat'), (1, 'bird')], 1),         # k = 1
        ([(10, 'x'), (20, 'y'), (30, 'z')], 3),             # k = length of list
        ([], 1),                                            # Empty list
        ([(1, 'a'), (1, 'b'), (1, 'c')], 2),                # Duplicate keys
    ]

    for i, (tuple_list, k) in enumerate(test_cases):
        print(f"Test Case {i + 1}:")
        print(f"Input: {tuple_list}, k = {k}")
        try:
            result = find_min_k_records(tuple_list, k)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
        print("---")

def pentagon_perimeter(side_length: float) -> float:
    """
    Calculate the perimeter of a regular pentagon.

    Parameters:
    side_length (float): The length of one side of the pentagon.

    Returns:
    float: The perimeter of the pentagon.

    Raises:
    ValueError: If the side length is not a positive number.
    """
    # Validate input: side length must be a positive number
    if not isinstance(side_length, (int, float)) or side_length <= 0:
        raise ValueError("Side length must be a positive number.")

    # A regular pentagon has 5 equal sides, so perimeter = 5 * side_length
    perimeter = 5 * side_length
    return perimeter

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        5,      # Normal case
        10.5,   # Decimal side length
        0,      # Edge case: zero (invalid)
        -3,     # Edge case: negative (invalid)
        "abc"   # Edge case: non-numeric (invalid)
    ]

    for side in test_cases:
        try:
            result = pentagon_perimeter(side)
            print(f"Side length: {side}, Perimeter: {result}")
        except ValueError as e:
            print(f"Side length: {side}, Error: {e}")


if __name__ == "__main__":
    pass
