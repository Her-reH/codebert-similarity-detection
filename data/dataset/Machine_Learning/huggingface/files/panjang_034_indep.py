from sklearn.neighbors import KNeighborsClassifier
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import joblib
from collections import Counter
import sys
from sklearn.model_selection import train_test_split
import random
from sklearn.preprocessing import StandardScaler


def swap_nth_with_n1(lst):
    """
    This function takes a list and swaps the position of every n-th element
    with the (n+1)-th element. If the list has an odd number of elements,
    the last element will remain in its original position.
    
    Parameters:
    lst (list): The input list of elements to be modified.
    
    Returns:
    list: The modified list with swapped positions.
    """
    
    # Iterate through the list in steps of 2 (n and n+1)
    for i in range(0, len(lst) - 1, 2):  # len(lst) - 1 to avoid index out of range
        # Swap elements at index i (n-th) and i+1 (n+1-th)
        lst[i], lst[i + 1] = lst[i + 1], lst[i]
    
    return lst


def main():
    # Example list to demonstrate the function
    example_list = [1, 2, 3, 4, 5, 6, 7]
    print("Original list:", example_list)
    
    # Call the swap function and print the modified list
    modified_list = swap_nth_with_n1(example_list)
    print("Modified list after swapping:", modified_list)


if __name__ == "__main__":
    main()

def max_subarray_sum(arr: list) -> int:
    """
    Find the largest sum of a contiguous subarray in the given array using Kadane's Algorithm.

    Parameters:
    arr (list): A list of integers (can include negative numbers).

    Returns:
    int: The maximum sum of a contiguous subarray.
    """
    # Edge case: If the array is empty, return 0 (or handle as needed)
    if not arr:
        return 0

    # Initialize variables to track the maximum sum and the current sum
    max_sum = current_sum = arr[0]

    # Iterate through the array starting from the second element
    for num in arr[1:]:
        # Decide whether to start a new subarray or continue the current one
        current_sum = max(num, current_sum + num)
        # Update the maximum sum if the current sum is greater
        max_sum = max(max_sum, current_sum)

    return max_sum

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        [-2, 1, -3, 4, -1, 2, 1, -5, 4],  # Example with positive and negative numbers
        [1, 2, 3, 4, 5],                  # All positive numbers
        [-1, -2, -3, -4],                 # All negative numbers
        [],                               # Empty array
        [5],                              # Single element
        [-2, -3, 4, -1, -2, 1, 5, -3]     # Mixed numbers
    ]

    for test in test_cases:
        result = max_subarray_sum(test)
        print(f"Input: {test}")
        print(f"Maximum subarray sum: {result}")
        print("---")

def lucas_number(n: int) -> int | None:
    """
    Calculate the n'th Lucas number.

    Parameters:
    n (int): The index of the Lucas number to calculate.

    Returns:
    int | None: The n'th Lucas number, or None if n is negative.
    """
    # Handle invalid input
    if n < 0:
        return None

    # Base cases
    if n == 0:
        return 2
    if n == 1:
        return 1

    # Initialize the first two Lucas numbers
    a, b = 2, 1

    # Iterate to calculate the n'th Lucas number
    for _ in range(2, n + 1):
        a, b = b, a + b  # Update the values using the Lucas sequence formula

    return b

# Example usage
if __name__ == "__main__":
    test_cases = [
        0,  # Expected: 2
        1,  # Expected: 1
        5,  # Expected: 11
        10, # Expected: 123
        -1, # Expected: None (invalid input)
        20  # Expected: 15127
    ]

    for n in test_cases:
        result = lucas_number(n)
        print(f"Lucas number L({n}) = {result}")


if __name__ == "__main__":
    pass
