from pathlib import Path
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import sys
import pandas as pd
from sklearn.pipeline import Pipeline
import os
import math


def is_in_fibonacci(target: int) -> bool:
    """
    Check if the given number exists in the Fibonacci sequence.

    Parameters:
    target (int): The number to check.

    Returns:
    bool: True if the number is in the Fibonacci sequence, False otherwise.
    """
    # Handle edge case: Fibonacci sequence contains only non-negative numbers
    if target < 0:
        return False

    # Initialize the first two Fibonacci numbers
    a, b = 0, 1

    # Generate Fibonacci numbers until we reach or exceed the target
    while a <= target:
        if a == target:
            return True
        # Update Fibonacci numbers
        a, b = b, a + b

    # If we exit the loop, the target is not in the sequence
    return False


# Test cases
if __name__ == "__main__":
    test_cases = [
        0,  # True (F(0) = 0)
        1,  # True (F(1) = 1)
        2,  # True (F(3) = 2)
        3,  # True (F(4) = 3)
        4,  # False
        5,  # True (F(5) = 5)
        13, # True (F(7) = 13)
        -1, # False
        21, # True (F(8) = 21)
        22  # False
    ]

    for num in test_cases:
        result = is_in_fibonacci(num)
        print(f"Is {num} in the Fibonacci sequence? {result}")

def trim_tuples(tuple_list, k):
    """
    Trims the first k elements from each tuple in the given list of tuples.

    Parameters:
    tuple_list (list of tuples): The list of tuples to be trimmed.
    k (int): The number of elements to trim from the start of each tuple.

    Returns:
    list of tuples: A new list with each tuple trimmed by k elements.
    """
    # Validate inputs
    if not isinstance(tuple_list, list) or not all(isinstance(t, tuple) for t in tuple_list):
        raise ValueError("tuple_list must be a list of tuples.")
    
    if not isinstance(k, int) or k < 0:
        raise ValueError("k must be a non-negative integer.")

    # Trim each tuple in the list
    trimmed_tuples = []
    for tup in tuple_list:
        # Use slicing to trim the tuple
        trimmed_tup = tup[k:]  # Remove the first k elements
        trimmed_tuples.append(trimmed_tup)

    return trimmed_tuples

def main():
    # Example usage of trim_tuples function
    tuples = [(1, 2, 3, 4), (5, 6, 7, 8, 9), (10,)]
    k = 2
    result = trim_tuples(tuples, k)
    print("Original tuples:", tuples)
    print(f"Trimmed tuples (by {k}):", result)

if __name__ == "__main__":
    main()

def product_of_unique_numbers(numbers):
    """
    Calculate the product of unique numbers in a given list.
    
    Parameters:
    numbers (list): A list of numbers (can contain duplicates).
    
    Returns:
    int or float: The product of unique numbers. If the list is empty, returns 1 (multiplicative identity).
    """
    
    # Using a set to store unique numbers
    unique_numbers = set(numbers)

    # Initialize the product to 1 (multiplicative identity)
    product = 1

    # Check if there are unique numbers
    if not unique_numbers:
        return 1  # If there are no unique numbers, return 1

    # Iterate through the unique numbers and calculate the product
    for number in unique_numbers:
        product *= number  # Multiply the product by the current unique number

    return product

def main():
    # Example usage of the function
    numbers_list = [1, 2, 3, 2, 4, 1]  # List with duplicate numbers
    result = product_of_unique_numbers(numbers_list)
    print(f"The product of unique numbers in {numbers_list} is: {result}")

    # Additional test case: empty list
    empty_list = []
    result_empty = product_of_unique_numbers(empty_list)
    print(f"The product of unique numbers in {empty_list} is: {result_empty}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
