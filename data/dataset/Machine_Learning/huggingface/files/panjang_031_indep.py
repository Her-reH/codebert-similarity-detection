from sklearn.ensemble import RandomForestClassifier
import sys
from sklearn.preprocessing import StandardScaler
from pathlib import Path
import joblib
from sklearn.model_selection import train_test_split
import math
from collections import Counter
import os
import random
import matplotlib.pyplot as plt


from math import gcd
from functools import reduce

def find_gcd_of_array(arr: list) -> int:
    """
    Find the greatest common divisor (GCD) of all elements in the given array.

    Parameters:
    arr (list): A list of integers.

    Returns:
    int: The GCD of all elements in the array. Returns 0 if the array is empty.
    """
    # Handle edge case: empty array
    if not arr:
        return 0

    # Use reduce to apply the gcd function cumulatively to the array
    return reduce(gcd, arr)

# Example usage
if __name__ == "__main__":
    test_cases = [
        [12, 18, 24],  # Normal case
        [7, 13],       # Prime numbers
        [],            # Empty array
        [42],          # Single element
        [0, 10, 15],   # Contains zero
        [8, 8, 8]      # All elements are the same
    ]

    for test in test_cases:
        result = find_gcd_of_array(test)
        print(f"Input: {test}")
        print(f"GCD: {result}")
        print("---")

import heapq  # Import the heapq module for heap operations

def heap_sort(arr: list) -> list:
    """
    Sort a list in ascending order using the heap queue algorithm (heapsort).

    Parameters:
    arr (list): The list of elements to be sorted.

    Returns:
    list: The sorted list in ascending order.
    """
    # Edge case: If the list is empty or has only one element, return it as is
    if not arr or len(arr) <= 1:
        return arr

    # Step 1: Transform the list into a min-heap
    heapq.heapify(arr)

    # Step 2: Extract elements from the heap one by one and store them in a new list
    sorted_arr = []
    while arr:
        sorted_arr.append(heapq.heappop(arr))

    return sorted_arr

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [3, 1, 4, 1, 5, 9, 2, 6, 5],  # Normal case
        [],                            # Empty list
        [42],                          # Single element
        [5, 4, 3, 2, 1],               # Reverse sorted
        [1, 1, 1, 1],                  # All elements are the same
        [10, 7, 8, 9, 1, 5]            # Random order
    ]

    for test in test_cases:
        print(f"Input: {test}")
        sorted_result = heap_sort(test)
        print(f"Sorted: {sorted_result}")
        print("---")

def find_max_value(record_list, index):
    """
    Function to find the maximum value from a list of tuples based on a specified index attribute.
    
    Parameters:
    record_list (list): A list of tuples, where each tuple contains multiple attributes.
    index (int): The index of the attribute to compare for maximum value.
    
    Returns:
    tuple: The tuple that has the maximum value for the specified index attribute.
           Returns None if the list is empty or index is out of range.
    """
    # Check if the record list is empty
    if not record_list:
        return None

    # Initialize the maximum value and the corresponding tuple
    max_value = float('-inf')  # Start with the smallest possible value
    max_record = None

    # Iterate through each record in the record list
    for record in record_list:
        # Ensure the index is within the bounds of the tuple
        if index < len(record):
            current_value = record[index]
            # Update max_value and max_record if the current value is greater
            if current_value > max_value:
                max_value = current_value
                max_record = record
        else:
            print(f"Warning: Index {index} is out of range for record {record}")
    
    return max_record

# Example usage:
if __name__ == "__main__":
    records = [
        (1, 'Alice', 23),
        (2, 'Bob', 30),
        (3, 'Charlie', 25),
        (4, 'Diana', 30),
    ]
    
    # Find the record with the maximum age (index 2)
    max_record = find_max_value(records, 2)
    
    if max_record is not None:
        print(f"The record with the maximum value is: {max_record}")
    else:
        print("No records found.")


if __name__ == "__main__":
    pass
