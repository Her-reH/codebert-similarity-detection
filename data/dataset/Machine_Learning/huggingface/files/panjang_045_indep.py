from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import json
from sklearn.neighbors import KNeighborsClassifier
from pathlib import Path
import os
import sys
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline


def get_last_elements(lst: list) -> list:
    """
    Get the last element of each sublist in a given list.

    Parameters:
    lst (list): A list containing sublists.

    Returns:
    list: A list of the last elements from each sublist.
    """
    # Handle edge case: if the input list is empty
    if not lst:
        return []

    # Use list comprehension to extract the last element of each sublist
    last_elements = [sublist[-1] for sublist in lst if sublist]  # Skip empty sublists

    return last_elements


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [[1, 2, 3], [4, 5], [6]],  # Normal case
        [[], [7, 8], [9]],         # Empty sublist
        [],                        # Empty list
        [[10]],                    # Single sublist
        [[11, 12], [], [13, 14]],  # Mixed with empty sublists
        [[15, 16, 17]]             # Single sublist with multiple elements
    ]

    for test in test_cases:
        result = get_last_elements(test)
        print(f"Input: {test}")
        print(f"Last elements: {result}")
        print("---")

def calculate_parallelogram_area(base: float, height: float) -> float:
    """
    Calculate the area of a parallelogram.

    Parameters:
    base (float): The length of the base of the parallelogram.
    height (float): The height of the parallelogram (perpendicular to the base).

    Returns:
    float: The area of the parallelogram.

    Raises:
    ValueError: If either base or height is negative.
    """
    # Validate inputs: base and height must be non-negative
    if base < 0 or height < 0:
        raise ValueError("Base and height must be non-negative.")

    # Calculate the area using the formula: area = base * height
    area = base * height
    return area

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (5, 6),       # Normal case
        (0, 10),      # Base is zero
        (7.5, 4.2),   # Floating-point inputs
        (-3, 8),      # Negative base (should raise an error)
        (9, -2),      # Negative height (should raise an error)
    ]

    for base, height in test_cases:
        try:
            area = calculate_parallelogram_area(base, height)
            print(f"Base: {base}, Height: {height} -> Area: {area}")
        except ValueError as e:
            print(f"Base: {base}, Height: {height} -> Error: {e}")

def heapify(arr: list, n: int, i: int) -> None:
    """
    Helper function to heapify a subtree rooted at index i.
    
    Parameters:
    arr (list): The array to be heapified.
    n (int): Size of the heap.
    i (int): Index of the root of the subtree.
    """
    largest = i  # Initialize largest as root
    left = 2 * i + 1  # Left child index
    right = 2 * i + 2  # Right child index

    # If left child exists and is greater than root
    if left < n and arr[left] > arr[largest]:
        largest = left

    # If right child exists and is greater than the largest so far
    if right < n and arr[right] > arr[largest]:
        largest = right

    # If the largest is not the root, swap and heapify the affected subtree
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  # Swap
        heapify(arr, n, largest)  # Recursively heapify the subtree


def heap_sort(arr: list) -> list:
    """
    Sorts an array using Heap Sort algorithm.
    
    Parameters:
    arr (list): The array to be sorted.
    
    Returns:
    list: The sorted array.
    """
    n = len(arr)

    # Edge case: If the array is empty or has only one element, return it
    if n <= 1:
        return arr

    # Build a max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # Swap the root (max element) with the last element
        heapify(arr, i, 0)  # Heapify the reduced heap

    return arr


# Test cases
if __name__ == "__main__":
    test_cases = [
        [12, 11, 13, 5, 6, 7],  # Normal case
        [],                     # Empty array
        [42],                   # Single element
        [3, 3, 3, 3],           # All elements are the same
        [9, 8, 7, 6, 5, 4],     # Descending order
        [1, 2, 3, 4, 5, 6]      # Already sorted
    ]

    for test in test_cases:
        sorted_arr = heap_sort(test)
        print(f"Input: {test}")
        print(f"Sorted: {sorted_arr}")
        print("---")

def find_quotient(dividend: float, divisor: float) -> float | None:
    """
    Calculate the quotient of two numbers.

    Parameters:
    dividend (float): The number to be divided.
    divisor (float): The number to divide by.

    Returns:
    float | None: The quotient of the two numbers, or None if division by zero occurs.
    """
    # Handle division by zero error
    if divisor == 0:
        print("Error: Division by zero is not allowed.")
        return None

    # Calculate and return the quotient
    return dividend / divisor

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (10, 2),    # Normal case
        (5, 0),     # Division by zero
        (0, 5),     # Dividend is zero
        (-10, 2),   # Negative dividend
        (10, -2),   # Negative divisor
        (7.5, 2.5), # Floating-point numbers
    ]

    for dividend, divisor in test_cases:
        result = find_quotient(dividend, divisor)
        print(f"Dividend: {dividend}, Divisor: {divisor}")
        print(f"Quotient: {result}")
        print("---")


if __name__ == "__main__":
    pass
