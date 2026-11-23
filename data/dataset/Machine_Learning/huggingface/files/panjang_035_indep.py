from sklearn.preprocessing import StandardScaler
import random
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import json
import os
from sklearn.neighbors import KNeighborsClassifier
import math
from sklearn.pipeline import Pipeline
from pathlib import Path
from collections import Counter


def sum_of_fifth_power_of_evens(n: int) -> int:
    """
    Calculate the sum of the fifth power of the first n even natural numbers.

    Parameters:
    n (int): The number of even natural numbers to consider.

    Returns:
    int: The sum of the fifth power of the first n even natural numbers.
    """
    # Edge case: If n is less than or equal to 0, return 0
    if n <= 0:
        return 0

    total_sum = 0  # Initialize the sum to 0

    # Iterate through the first n even natural numbers
    for i in range(1, n + 1):
        even_number = 2 * i  # Calculate the ith even natural number
        fifth_power = even_number**5  # Calculate the fifth power of the even number
        total_sum += fifth_power  # Add the fifth power to the total sum

    return total_sum


# Test cases to verify the function
if __name__ == "__main__":
    # Test case 1: n = 1 (first even number is 2)
    print(sum_of_fifth_power_of_evens(1))  # Expected: 2^5 = 32

    # Test case 2: n = 3 (first 3 even numbers are 2, 4, 6)
    print(sum_of_fifth_power_of_evens(3))  # Expected: 2^5 + 4^5 + 6^5 = 32 + 1024 + 7776 = 8832

    # Test case 3: n = 0 (no numbers to consider)
    print(sum_of_fifth_power_of_evens(0))  # Expected: 0

    # Test case 4: n = 5 (first 5 even numbers are 2, 4, 6, 8, 10)
    print(sum_of_fifth_power_of_evens(5))  # Expected: 2^5 + 4^5 + 6^5 + 8^5 + 10^5 = 32 + 1024 + 7776 + 32768 + 100000 = 141600

def snake_to_camel(snake_str: str) -> str:
    """
    Convert a snake_case string to camelCase.

    Parameters:
    snake_str (str): The input string in snake_case format.

    Returns:
    str: The converted string in camelCase format.
    """
    # Split the snake_case string into parts using underscore as the delimiter
    parts = snake_str.split('_')
    
    # Handle edge case: if the string is empty or has no underscores
    if not parts:
        return snake_str
    
    # Capitalize the first letter of each part except the first one
    camel_case = parts[0] + ''.join(word.capitalize() for word in parts[1:])
    
    return camel_case

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        "hello_world",       # Basic case
        "this_is_a_test",    # Multiple underscores
        "single",            # No underscores
        "",                  # Empty string
        "_leading_underscore",  # Leading underscore
        "trailing_underscore_", # Trailing underscore
        "multiple__underscores" # Multiple consecutive underscores
    ]

    for test in test_cases:
        result = snake_to_camel(test)
        print(f"Input: '{test}'")
        print(f"Output: '{result}'")
        print("---")

def sum_of_squares_of_odd_numbers(n: int) -> int:
    """
    Calculate the sum of squares of the first n odd natural numbers.

    Parameters:
    n (int): The number of odd natural numbers to consider.

    Returns:
    int: The sum of squares of the first n odd natural numbers.
    """
    # Edge case: If n is less than or equal to 0, return 0
    if n <= 0:
        return 0

    # Initialize the sum to 0
    total_sum = 0

    # Iterate through the first n odd numbers
    for i in range(1, 2 * n, 2):
        total_sum += i ** 2  # Add the square of the current odd number to the total sum

    return total_sum


# Test cases to verify the function
if __name__ == "__main__":
    # Test case 1: n = 3 (1^2 + 3^2 + 5^2 = 1 + 9 + 25 = 35)
    print(sum_of_squares_of_odd_numbers(3))  # Expected output: 35

    # Test case 2: n = 1 (1^2 = 1)
    print(sum_of_squares_of_odd_numbers(1))  # Expected output: 1

    # Test case 3: n = 0 (no numbers to consider)
    print(sum_of_squares_of_odd_numbers(0))  # Expected output: 0

    # Test case 4: n = 5 (1^2 + 3^2 + 5^2 + 7^2 + 9^2 = 1 + 9 + 25 + 49 + 81 = 165)
    print(sum_of_squares_of_odd_numbers(5))  # Expected output: 165

def check_last_element_even_odd(arr: list[int], p: int) -> str:
    """
    Check if the last element of the array is even or odd after performing an operation p times.

    Parameters:
    arr (list[int]): The input array of integers.
    p (int): The number of times to perform the operation.

    Returns:
    str: "Even" if the last element is even, "Odd" if it's odd, or "Array is empty" if the array is empty.
    """
    # Edge case: If the array is empty
    if not arr:
        return "Array is empty"

    # Perform the operation p times
    for _ in range(p):
        for i in range(len(arr)):
            arr[i] += 1

    # Check if the last element is even or odd
    last_element = arr[-1]
    if last_element % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3], 1),       # Normal case
        ([], 5),              # Empty array
        ([10], 3),            # Single element
        ([-1, -2, -3], 2),    # Negative numbers
        ([0, 0, 0], 100)      # Large p
    ]

    for arr, p in test_cases:
        result = check_last_element_even_odd(arr, p)
        print(f"Input array: {arr}, p: {p}")
        print(f"Result: {result}")
        print("---")

def find_majority_element(sorted_array):
    """
    This function checks for a majority element in a given sorted array.
    
    :param sorted_array: List[int] - A sorted array of integers
    :return: int or None - The majority element if it exists, otherwise None
    """
    
    n = len(sorted_array)
    
    # If the array is empty, there can be no majority element
    if n == 0:
        return None
    
    # The candidate for majority element is the middle element
    candidate = sorted_array[n // 2]
    
    # Count how many times the candidate appears in the array
    count = 0
    for num in sorted_array:
        if num == candidate:
            count += 1
    
    # A majority element must appear more than n/2 times
    if count > n // 2:
        return candidate
    
    return None  # If no majority element exists


def main():
    # Example sorted array
    sorted_array = [1, 1, 2, 2, 2, 2, 3, 4, 4]
    
    # Finding the majority element
    majority_element = find_majority_element(sorted_array)
    
    if majority_element is not None:
        print(f"The majority element is: {majority_element}")
    else:
        print("There is no majority element in the array.")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
