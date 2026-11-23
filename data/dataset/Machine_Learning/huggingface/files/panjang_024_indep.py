import joblib
import sys
import json
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import numpy as np
from collections import Counter
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import random
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier


def is_sorted(arr: list, ascending: bool = True) -> bool:
    """
    Check if a list is sorted in either ascending or descending order.

    Parameters:
    arr (list): The list to check.
    ascending (bool): If True, checks for ascending order; if False, checks for descending order.

    Returns:
    bool: True if the list is sorted, False otherwise.
    """
    # Handle edge cases: empty list or list with one element
    if not arr or len(arr) == 1:
        return True

    # Check for ascending order
    if ascending:
        for i in range(len(arr) - 1):
            if arr[i] > arr[i + 1]:
                return False
    # Check for descending order
    else:
        for i in range(len(arr) - 1):
            if arr[i] < arr[i + 1]:
                return False

    return True


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3, 4, 5], True),  # Ascending sorted
        ([5, 4, 3, 2, 1], False),  # Descending sorted
        ([1, 3, 2, 4, 5], False),  # Not sorted
        ([], True),  # Empty list
        ([42], True),  # Single element
        ([1, 1, 1, 1], True),  # All elements equal
        ([5, 5, 3, 3, 1], False),  # Descending with duplicates
    ]

    for arr, expected in test_cases:
        result = is_sorted(arr, ascending=True)
        print(f"Input: {arr}")
        print(f"Is sorted (ascending)? {result}")
        print(f"Expected: {expected}")
        print("---")

def are_elements_unique(arr: list) -> bool:
    """
    Check if all elements in the given list are unique.

    Parameters:
    arr (list): The list to check for uniqueness.

    Returns:
    bool: True if all elements are unique, False otherwise.
    """
    # Edge case: If the list is empty or has only one element, it is trivially unique
    if len(arr) <= 1:
        return True

    # Use a set to track seen elements
    seen = set()

    for element in arr:
        # If the element is already in the set, it's a duplicate
        if element in seen:
            return False
        # Otherwise, add it to the set
        seen.add(element)

    # If no duplicates are found, return True
    return True

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3, 4, 5],  # All unique
        [1, 2, 2, 3, 4],  # Duplicates present
        [],               # Empty list
        [42],             # Single element
        ["a", "b", "c"],  # Unique strings
        ["a", "a", "b"],  # Duplicate strings
        [1, "1", 2],      # Mixed types, unique
        [1, "1", 1]       # Mixed types, duplicates
    ]

    for test in test_cases:
        result = are_elements_unique(test)
        print(f"Input: {test}")
        print(f"Are elements unique? {result}")
        print("---")

from math import comb  # comb(n, k) is the binomial coefficient C(n, k)

def sum_of_binomial_products(n: int) -> int:
    """
    Compute the sum of products of binomial coefficients C(n, k) * C(n, k+1) for k from 0 to n-1.

    Parameters:
    n (int): The upper limit for the binomial coefficients.

    Returns:
    int: The sum of the products.
    """
    if n < 1:
        return 0  # Edge case: no valid k for n < 1

    total_sum = 0
    for k in range(n):
        # Compute C(n, k) and C(n, k+1)
        binom_k = comb(n, k)
        binom_k_plus_1 = comb(n, k + 1)
        # Add the product to the total sum
        total_sum += binom_k * binom_k_plus_1

    return total_sum

# Test cases
if __name__ == "__main__":
    test_cases = [0, 1, 2, 3, 4, 5]
    for n in test_cases:
        result = sum_of_binomial_products(n)
        print(f"n = {n}, Sum of products = {result}")


if __name__ == "__main__":
    pass
