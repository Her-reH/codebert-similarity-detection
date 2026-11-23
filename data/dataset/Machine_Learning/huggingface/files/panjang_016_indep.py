from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
import math
import os
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import sys


def rearrange_pos_neg(arr: list) -> list:
    """
    Rearranges positive and negative numbers in a given array using a lambda function.
    Positive numbers come first, followed by negative numbers, while maintaining their relative order.

    Parameters:
    arr (list): A list of integers to be rearranged.

    Returns:
    list: A rearranged list with positive numbers first, followed by negative numbers.
    """
    # Use the sorted function with a lambda as the key
    # The lambda function assigns 0 to positive numbers and 1 to negative numbers
    # This ensures positive numbers come before negative numbers
    # The `stable=True` ensures the relative order of elements is preserved
    return sorted(arr, key=lambda x: 1 if x < 0 else 0)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [3, -1, 2, -4, 5],  # Mixed positive and negative numbers
        [-1, -2, -3],       # All negative numbers
        [1, 2, 3],          # All positive numbers
        [],                 # Empty array
        [0, -1, 1],         # Includes zero
        [5, -3, 0, -2, 4]   # Mixed with zero
    ]

    for test in test_cases:
        result = rearrange_pos_neg(test)
        print(f"Input: {test}")
        print(f"Rearranged: {result}")
        print("---")

def count_modular_inverses(arr, p):
    """
    Count the elements in the array that have their modular inverse equal to themselves
    under the given prime number p.

    Parameters:
    arr (list): The input array of integers.
    p (int): A prime number for calculating modular inverses.

    Returns:
    int: The count of elements having modular inverse equal to themselves.
    """
    
    # Initialize the count of valid elements
    count = 0
    
    # Define the valid values that satisfy the condition
    valid_values = {1, p - 1}
    
    # Iterate through each element in the array
    for num in arr:
        # Check if the number is in the set of valid values
        if num in valid_values:
            count += 1
            
    return count

def main():
    # Example usage of the function
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, p - 1]  # p can be defined
    p = 11  # Example prime number
    result = count_modular_inverses(arr, p)
    print(f"The count of elements with modular inverse equal to themselves under {p} is: {result}")

if __name__ == "__main__":
    main()

def reverse_each_list(list_of_lists: list[list]) -> list[list]:
    """
    Reverse each individual list in a given list of lists.

    Parameters:
    list_of_lists (list[list]): A list containing multiple lists.

    Returns:
    list[list]: A new list of lists where each inner list is reversed.
    """
    # Use list comprehension to reverse each inner list
    return [inner_list[::-1] for inner_list in list_of_lists]

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],  # Normal case
        [[], [1], [2, 3]],                  # Edge case: empty list and single-element lists
        [[1]],                              # Single list with one element
        [],                                 # Empty list of lists
        [[1, 2], [3, 4], [5, 6]],           # Lists with even lengths
        [[1, 2, 3], [4, 5], [6]]            # Lists with varying lengths
    ]

    for test in test_cases:
        print(f"Input: {test}")
        result = reverse_each_list(test)
        print(f"Output: {result}")
        print("---")


if __name__ == "__main__":
    pass
