from pathlib import Path
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import os
from collections import Counter
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import random


def multiply_adjacent_elements(input_tuple):
    """
    Multiplies adjacent elements of the given tuple.
    
    Parameters:
    input_tuple (tuple): A tuple of numbers (integers or floats).
    
    Returns:
    tuple: A new tuple containing the products of adjacent elements.
    """
    # Check if the input is a tuple and has at least two elements
    if not isinstance(input_tuple, tuple):
        raise ValueError("Input must be a tuple.")
    if len(input_tuple) < 2:
        raise ValueError("Tuple must contain at least two elements.")
    
    # Initialize an empty list to store the results
    result = []
    
    # Loop through the tuple and multiply adjacent elements
    for i in range(len(input_tuple) - 1):
        product = input_tuple[i] * input_tuple[i + 1]
        result.append(product)
    
    # Convert the result list back into a tuple before returning it
    return tuple(result)

def main():
    # Example tuple to test the function
    example_tuple = (2, 3, 5, 7)
    
    # Call the function and print the result
    result = multiply_adjacent_elements(example_tuple)
    print(f"Input Tuple: {example_tuple}")
    print(f"Products of Adjacent Elements: {result}")

if __name__ == "__main__":
    main()

def find_pairs(elements: tuple) -> dict:
    """
    Assigns each element its pair elements from other similar pairs in the given tuple.

    Parameters:
    elements (tuple): A tuple of elements to process.

    Returns:
    dict: A dictionary where each key is an element, and the value is a list of its pairs.
    """
    # Handle edge case: empty tuple
    if not elements:
        return {}

    # Dictionary to store pairs
    pairs = {}

    # Iterate through the tuple to find pairs
    for element in elements:
        if element in pairs:
            pairs[element].append(element)  # Add to existing pair list
        else:
            pairs[element] = []  # Initialize with an empty list

    return pairs

# Example usage
if __name__ == "__main__":
    test_cases = [
        (1, 2, 3, 2, 4, 1, 5),  # Normal case
        (),                     # Empty tuple
        (1, 1, 1, 1),           # All elements are the same
        (1, 2, 3, 4),           # No pairs
        ("a", "b", "a", "c")    # String elements
    ]

    for test in test_cases:
        result = find_pairs(test)
        print(f"Input: {test}")
        print(f"Pairs: {result}")
        print("---")

def find_median_sorted_arrays(arr1: list, arr2: list) -> float:
    """
    Find the median of two sorted arrays of the same size.

    Parameters:
    arr1 (list): The first sorted array.
    arr2 (list): The second sorted array.

    Returns:
    float: The median of the combined sorted arrays.

    Raises:
    ValueError: If the input arrays are not of the same size or are empty.
    """
    # Check if the arrays are of the same size and not empty
    if not arr1 or not arr2:
        raise ValueError("Input arrays cannot be empty.")
    if len(arr1) != len(arr2):
        raise ValueError("Input arrays must be of the same size.")

    # Combine the two arrays
    combined = sorted(arr1 + arr2)
    n = len(combined)

    # Calculate the median
    if n % 2 == 1:
        # If the length is odd, return the middle element
        return combined[n // 2]
    else:
        # If the length is even, return the average of the two middle elements
        mid1 = combined[n // 2 - 1]
        mid2 = combined[n // 2]
        return (mid1 + mid2) / 2


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 3, 5], [2, 4, 6]),  # Normal case
        ([1, 2, 3], [4, 5, 6]),  # Non-overlapping arrays
        ([1, 1, 1], [1, 1, 1]),  # All elements are the same
        ([], [1, 2, 3]),         # Empty array (should raise error)
        ([1, 2], [3, 4, 5])      # Arrays of different sizes (should raise error)
    ]

    for arr1, arr2 in test_cases:
        try:
            median = find_median_sorted_arrays(arr1, arr2)
            print(f"Input: arr1 = {arr1}, arr2 = {arr2}")
            print(f"Median: {median}")
        except ValueError as e:
            print(f"Input: arr1 = {arr1}, arr2 = {arr2}")
            print(f"Error: {e}")
        print("---")

def perrin_number(n: int) -> int:
    """
    Calculate the n'th Perrin number using recursion.

    The Perrin sequence is defined as:
    P(0) = 3, P(1) = 0, P(2) = 2
    P(n) = P(n-2) + P(n-3) for n > 2

    Parameters:
    n (int): The index of the Perrin number to calculate.

    Returns:
    int: The n'th Perrin number.

    Raises:
    ValueError: If n is negative.
    """
    # Handle edge case: negative input
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")

    # Base cases for the Perrin sequence
    if n == 0:
        return 3
    elif n == 1:
        return 0
    elif n == 2:
        return 2

    # Recursive case: P(n) = P(n-2) + P(n-3)
    return perrin_number(n - 2) + perrin_number(n - 3)


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (0, 3),  # P(0) = 3
        (1, 0),  # P(1) = 0
        (2, 2),  # P(2) = 2
        (3, 3),  # P(3) = P(1) + P(0) = 0 + 3 = 3
        (4, 2),  # P(4) = P(2) + P(1) = 2 + 0 = 2
        (5, 5),  # P(5) = P(3) + P(2) = 3 + 2 = 5
        (6, 5),  # P(6) = P(4) + P(3) = 2 + 3 = 5
        (7, 7),  # P(7) = P(5) + P(4) = 5 + 2 = 7
        (8, 10), # P(8) = P(6) + P(5) = 5 + 5 = 10
    ]

    # Run tests
    for n, expected in test_cases:
        result = perrin_number(n)
        print(f"P({n}) = {result} (Expected: {expected})")
        assert result == expected, f"Test failed for n = {n}"

    print("All tests passed!")


if __name__ == "__main__":
    pass
