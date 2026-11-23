from pathlib import Path
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys
from sklearn.linear_model import LogisticRegression
import joblib
import numpy as np
import json
import os


def remove_duplicates_from_tuple(input_tuple: tuple) -> tuple:
    """
    Removes duplicate elements from a tuple while preserving the order.

    Parameters:
    input_tuple (tuple): The input tuple from which duplicates need to be removed.

    Returns:
    tuple: A new tuple with duplicates removed.
    """
    # Use a set to track seen elements and a list to preserve order
    seen = set()
    unique_elements = []

    for element in input_tuple:
        if element not in seen:
            seen.add(element)  # Mark the element as seen
            unique_elements.append(element)  # Add it to the list of unique elements

    # Convert the list of unique elements back to a tuple
    return tuple(unique_elements)

# Example usage
if __name__ == "__main__":
    test_cases = [
        (1, 2, 3, 2, 4, 5, 1),  # Normal case with duplicates
        (1, 1, 1, 1),           # All elements are the same
        (),                     # Empty tuple
        (42,),                  # Single element
        ("a", "b", "a", "c"),   # Duplicates with strings
        (1, 2, 3, 4, 5)         # No duplicates
    ]

    for test in test_cases:
        result = remove_duplicates_from_tuple(test)
        print(f"Input: {test}")
        print(f"Result: {result}")
        print("---")

from itertools import combinations

def find_all_combinations(elements: list) -> list:
    """
    Find all possible combinations of the elements in a given list.

    Parameters:
    elements (list): The input list of elements.

    Returns:
    list: A list of tuples, where each tuple represents a combination of elements.
    """
    # Handle edge case: empty list
    if not elements:
        return []

    all_combinations = []
    # Generate combinations of all possible lengths (from 1 to the length of the list)
    for r in range(1, len(elements) + 1):
        # Use itertools.combinations to generate combinations of length r
        all_combinations.extend(combinations(elements, r))

    return all_combinations

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [1, 2, 3],  # Normal case
        [],         # Empty list
        ["a"],      # Single element
        [1, 1, 2],  # List with duplicates
    ]

    for test in test_cases:
        print(f"Input: {test}")
        result = find_all_combinations(test)
        print(f"All combinations: {result}")
        print("---")

def find_single_element(arr: list) -> int:
    """
    Find the element that appears only once in a sorted array where all other elements appear twice.

    Parameters:
    arr (list): A sorted list of integers where all elements except one appear exactly twice.

    Returns:
    int: The element that appears only once.

    Raises:
    ValueError: If the input array is empty or invalid.
    """
    # Edge case: Handle empty array
    if not arr:
        raise ValueError("Input array is empty.")

    # Edge case: Handle array with only one element
    if len(arr) == 1:
        return arr[0]

    # Initialize pointers for binary search
    left, right = 0, len(arr) - 1

    while left < right:
        mid = left + (right - left) // 2  # Avoid overflow

        # Check if mid is even or odd to determine the search direction
        if mid % 2 == 1:
            mid -= 1  # Ensure mid is always even to compare pairs

        # If the pair is not matching, the single element is on the left
        if arr[mid] != arr[mid + 1]:
            right = mid
        else:
            # Otherwise, the single element is on the right
            left = mid + 2

    # The single element is at the left pointer
    return arr[left]

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        [1, 1, 2, 3, 3, 4, 4, 8, 8],  # Single element is 2
        [3, 3, 7, 7, 10, 11, 11],     # Single element is 10
        [1],                          # Single element is 1
        [1, 1, 2, 2, 3, 3, 4],        # Single element is 4
        [5, 5, 6, 6, 7, 7, 8, 8, 9],  # Single element is 9
    ]

    for test in test_cases:
        try:
            result = find_single_element(test)
            print(f"Input: {test}")
            print(f"Single element: {result}")
            print("---")
        except ValueError as e:
            print(f"Input: {test}")
            print(f"Error: {e}")
            print("---")

def find_union(*tuples):
    """
    Find the union of elements from the given tuples.

    Parameters:
    *tuples: Variable number of tuples containing elements.

    Returns:
    set: A set containing the union of all elements from the tuples.
    """
    # Initialize an empty set to store the union of elements
    union_set = set()

    # Iterate through each tuple and add its elements to the set
    for t in tuples:
        union_set.update(t)  # Update the set with elements from the current tuple

    return union_set

# Example usage
if __name__ == "__main__":
    # Test cases
    tuple1 = (1, 2, 3)
    tuple2 = (3, 4, 5)
    tuple3 = (5, 6, 7)

    # Find the union of the tuples
    result = find_union(tuple1, tuple2, tuple3)
    print(f"Union of {tuple1}, {tuple2}, and {tuple3}: {result}")

    # Edge case: Empty tuples
    empty_tuple1 = ()
    empty_tuple2 = ()
    result_empty = find_union(empty_tuple1, empty_tuple2)
    print(f"Union of empty tuples: {result_empty}")

    # Edge case: Single tuple
    single_tuple = (10, 20, 30)
    result_single = find_union(single_tuple)
    print(f"Union of a single tuple: {result_single}")


if __name__ == "__main__":
    pass
