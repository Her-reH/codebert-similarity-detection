from sklearn.linear_model import LogisticRegression
import json
import joblib
import os
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline


def maximize_tuples(tuple1, tuple2):
    """
    This function takes two tuples of numeric values and returns a new tuple
    containing the maximum values from each corresponding position.

    :param tuple1: First tuple of numeric values
    :param tuple2: Second tuple of numeric values
    :return: A tuple containing the maximum values from tuple1 and tuple2
    :raises ValueError: If the input tuples are not of the same length
    """
    
    # Check if both tuples have the same length
    if len(tuple1) != len(tuple2):
        raise ValueError("Both tuples must be of the same length")
    
    # Use a generator expression to create a new tuple with the maximum values
    max_tuple = tuple(max(a, b) for a, b in zip(tuple1, tuple2))
    
    return max_tuple

def main():
    # Example tuples
    tuple_a = (3, 5, 1, 8)
    tuple_b = (2, 7, 4, 6)

    # Calling the maximize_tuples function
    result = maximize_tuples(tuple_a, tuple_b)
    
    # Output the result
    print("Maximized Tuple:", result)

if __name__ == "__main__":
    main()

import math

def is_perfect_number(n: int) -> bool:
    """
    Check if a number is a perfect number.

    Parameters:
    n (int): The number to check.

    Returns:
    bool: True if the number is perfect, False otherwise.
    """
    if n < 2:
        return False  # Perfect numbers start from 6

    # Find the sum of proper divisors
    divisors_sum = 1  # 1 is a proper divisor for all n > 1
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            divisors_sum += i
            if i != n // i:  # Avoid adding the same divisor twice for perfect squares
                divisors_sum += n // i

    return divisors_sum == n

def square_root_of_perfect_number(n: int) -> float | None:
    """
    Find the square root of a perfect number.

    Parameters:
    n (int): The number to find the square root of.

    Returns:
    float | None: The square root if the number is perfect, None otherwise.
    """
    if not isinstance(n, int) or n < 1:
        raise ValueError("Input must be a positive integer.")

    if not is_perfect_number(n):
        return None  # Return None if the number is not perfect

    return math.sqrt(n)

# Example usage
if __name__ == "__main__":
    test_cases = [6, 28, 496, 8128, 10, 1, -5, "invalid"]
    for num in test_cases:
        try:
            result = square_root_of_perfect_number(num)
            print(f"Input: {num}")
            print(f"Square root: {result}")
            print("---")
        except ValueError as e:
            print(f"Input: {num}")
            print(f"Error: {e}")
            print("---")

def alternate_elements(input_list: list) -> list:
    """
    Create a new list by taking alternate elements from the given list.

    Parameters:
    input_list (list): The original list from which alternate elements are to be selected.

    Returns:
    list: A new list containing alternate elements from the input list.
    """
    # Use list slicing to extract alternate elements
    # [start:stop:step] where step=2 selects every second element
    return input_list[::2]

# Example usage and testing
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        [1, 2, 3, 4, 5],  # Normal case
        [],               # Empty list
        [10],             # Single element
        ["a", "b", "c", "d", "e", "f"],  # List of strings
        [1.1, 2.2, 3.3, 4.4, 5.5],       # List of floats
        [True, False, True, False]       # List of booleans
    ]

    for test in test_cases:
        result = alternate_elements(test)
        print(f"Input: {test}")
        print(f"Alternate elements: {result}")
        print("---")


if __name__ == "__main__":
    pass
