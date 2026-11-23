import sys
import pandas as pd
from pathlib import Path
import joblib
import numpy as np
from sklearn.pipeline import Pipeline
import json
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import math


def modulo_division(list1, list2):
    """
    Perform modulo division of two lists using map and lambda function.

    Parameters:
    list1 (list): The first list of numbers (dividends).
    list2 (list): The second list of numbers (divisors).

    Returns:
    list: A list of results from the modulo division of corresponding elements.
          If the lists are of unequal length, returns None.
          If division by zero occurs, returns None.
    """
    # Edge case: Check if the lists are of equal length
    if len(list1) != len(list2):
        print("Error: Lists must be of equal length.")
        return None

    # Edge case: Check for division by zero
    if 0 in list2:
        print("Error: Division by zero is not allowed.")
        return None

    # Use map and lambda to perform modulo division
    result = list(map(lambda x, y: x % y, list1, list2))
    return result


# Example usage
if __name__ == "__main__":
    # Test cases
    test_case1 = ([10, 20, 30], [3, 5, 7])  # Normal case
    test_case2 = ([15, 25, 35], [2, 0, 4])  # Division by zero
    test_case3 = ([1, 2, 3], [4, 5])        # Unequal lengths
    test_case4 = ([7, 14, 21], [2, 7, 3])   # Normal case

    # Run tests
    print("Test Case 1:", modulo_division(*test_case1))  # Expected: [1, 0, 2]
    print("Test Case 2:", modulo_division(*test_case2))  # Expected: Error, None
    print("Test Case 3:", modulo_division(*test_case3))  # Expected: Error, None
    print("Test Case 4:", modulo_division(*test_case4))  # Expected: [1, 0, 0]

def count_consecutive_duplicates(numbers: list) -> dict:
    """
    Count the frequency of consecutive duplicate elements in a list of numbers.

    Parameters:
    numbers (list): A list of integers or floats.

    Returns:
    dict: A dictionary where keys are the elements and values are the counts of consecutive duplicates.
    """
    # Handle edge case: empty list
    if not numbers:
        return {}

    # Initialize variables
    result = {}
    current_element = numbers[0]
    count = 1

    # Iterate through the list starting from the second element
    for num in numbers[1:]:
        if num == current_element:
            count += 1  # Increment count for consecutive duplicates
        else:
            # Store the count for the current element if it has consecutive duplicates
            if count > 1:
                result[current_element] = result.get(current_element, 0) + count
            current_element = num  # Reset for the new element
            count = 1  # Reset count

    # Handle the last element or sequence
    if count > 1:
        result[current_element] = result.get(current_element, 0) + count

    return result

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 1, 2, 3, 3, 3, 4, 4, 5],  # Normal case
        [1, 2, 3, 4, 5],              # No consecutive duplicates
        [],                           # Empty list
        [7, 7, 7, 7],                 # All elements are the same
        [1, 1, 2, 2, 2, 3, 3, 3, 3],  # Multiple consecutive duplicates
        [42],                         # Single element
    ]

    for test in test_cases:
        print(f"Input: {test}")
        print(f"Consecutive Duplicates: {count_consecutive_duplicates(test)}")
        print("---")

def sum_between_indices(lst: list, start: int, end: int) -> int:
    """
    Calculate the sum of numbers in a list between the specified start and end indices (inclusive).

    Parameters:
    lst (list): The list of numbers.
    start (int): The starting index (inclusive).
    end (int): The ending index (inclusive).

    Returns:
    int: The sum of numbers between the indices, or 0 if the indices are invalid.
    """
    # Handle edge cases: empty list or invalid indices
    if not lst or start < 0 or end >= len(lst) or start > end:
        return 0

    # Use list slicing to get the sublist and calculate the sum
    sublist = lst[start:end + 1]
    return sum(sublist)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # Normal case
    print(sum_between_indices(test_list, 2, 5))  # Output: 18 (3 + 4 + 5 + 6)
    
    # Edge case: start and end are the same
    print(sum_between_indices(test_list, 3, 3))  # Output: 4 (only 4)
    
    # Edge case: invalid indices
    print(sum_between_indices(test_list, -1, 5))  # Output: 0 (invalid start index)
    print(sum_between_indices(test_list, 2, 15))  # Output: 0 (invalid end index)
    print(sum_between_indices(test_list, 7, 5))   # Output: 0 (start > end)
    
    # Edge case: empty list
    print(sum_between_indices([], 2, 5))          # Output: 0 (empty list)


if __name__ == "__main__":
    pass
