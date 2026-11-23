import numpy as np
from collections import Counter
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import sys


def frequency_of_largest(arr: list) -> int:
    """
    Find the frequency of the largest value in a given array.

    Parameters:
    arr (list): A list of integers or floats.

    Returns:
    int: The frequency of the largest value in the array.
          Returns 0 if the array is empty.
    """
    # Handle edge case: empty array
    if not arr:
        return 0

    # Find the largest value in the array
    largest_value = max(arr)

    # Count the frequency of the largest value
    frequency = arr.count(largest_value)

    return frequency

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [1, 2, 3, 4, 4],  # Normal case
        [5, 5, 5, 5],     # All elements are the same
        [],               # Empty array
        [42],             # Single element
        [1, 3, 3, 2, 3],  # Largest value appears multiple times
        [-1, -2, -3, -3]  # Negative numbers
    ]

    for test in test_cases:
        result = frequency_of_largest(test)
        print(f"Input: {test}")
        print(f"Frequency of the largest value: {result}")
        print("---")

import math

def count_digits_in_factorial(n: int) -> int:
    """
    Count the number of digits in the factorial of a given number.

    Parameters:
    n (int): The number for which the factorial is to be calculated.

    Returns:
    int: The number of digits in the factorial of n.
    """
    # Handle edge case: factorial of 0 or 1 is 1, which has 1 digit
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:
        return 1

    # Calculate the factorial using the math module for efficiency
    factorial = math.factorial(n)

    # Convert the factorial to a string and count its length
    return len(str(factorial))

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        0,  # Edge case: factorial of 0
        1,  # Edge case: factorial of 1
        5,  # Factorial is 120 (3 digits)
        10, # Factorial is 3628800 (7 digits)
        20, # Larger number
        -1  # Invalid input (negative number)
    ]

    for n in test_cases:
        try:
            result = count_digits_in_factorial(n)
            print(f"Number of digits in {n}! is: {result}")
        except ValueError as e:
            print(f"Error: {e}")

def find_largest_k(x: int, y: int, limit: int = None) -> int | None:
    """
    Find the largest possible value of k such that k % x == y.

    Parameters:
    x (int): The divisor.
    y (int): The remainder.
    limit (int): Optional upper limit for k. If None, k is unbounded.

    Returns:
    int | None: The largest k satisfying the condition, or None if no solution exists.
    """
    # Handle edge cases
    if x == 0:
        return None  # Division by zero is undefined
    if y >= x:
        return None  # No solution since k % x cannot be >= x

    # Calculate the largest k
    if limit is None:
        # If no limit, k can be arbitrarily large
        return float('inf')  # Represent unbounded k
    else:
        # Find the largest k <= limit that satisfies k % x == y
        k = limit - (limit % x) + y
        if k > limit:
            k -= x
        return k

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (10, 3, 100),  # Normal case
        (5, 7, 50),    # y >= x, no solution
        (0, 0, 100),   # x == 0, no solution
        (1, 0, 100),   # x == 1, k can be any multiple of 1
        (3, 2, None),  # No limit, k is unbounded
        (4, 1, 10)     # k must be <= 10
    ]

    for x, y, limit in test_cases:
        result = find_largest_k(x, y, limit)
        print(f"x = {x}, y = {y}, limit = {limit} -> Largest k: {result}")

def square_elements(input_list: list) -> list:
    """
    Calculate the squares of individual elements in a list using a lambda function.

    Parameters:
    input_list (list): A list of numbers (integers or floats).

    Returns:
    list: A new list containing the squares of the input elements.
    """
    # Use the map function with a lambda to square each element
    squared_list = list(map(lambda x: x ** 2, input_list))
    return squared_list


# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        [1, 2, 3, 4],  # Positive integers
        [-1, -2, -3],  # Negative integers
        [0.5, 1.5, 2.5],  # Floats
        [],  # Empty list
        [0],  # Single element (zero)
    ]

    for test in test_cases:
        result = square_elements(test)
        print(f"Input: {test}")
        print(f"Squared elements: {result}")
        print("---")


if __name__ == "__main__":
    pass
