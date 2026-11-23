from collections import Counter
import random
import os
import sys
import math
import matplotlib.pyplot as plt
import pandas as pd
import json
from sklearn.neighbors import KNeighborsClassifier
import joblib


def sum_tuple_elements(tuple_list: list[tuple]) -> list:
    """
    Calculate the summation of elements in each tuple within the given list.

    Parameters:
    tuple_list (list[tuple]): A list of tuples containing numeric elements.

    Returns:
    list: A list of sums corresponding to each tuple's elements.
    """
    # Initialize an empty list to store the sums
    sums = []

    # Iterate through each tuple in the list
    for t in tuple_list:
        try:
            # Calculate the sum of the tuple's elements
            tuple_sum = sum(t)
            sums.append(tuple_sum)
        except TypeError:
            # Handle cases where tuple contains non-numeric elements
            print(f"Warning: Tuple {t} contains non-numeric elements and will be skipped.")
            continue

    return sums

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [(1, 2, 3), (4, 5), (6,)],  # Normal case
        [],                          # Empty list
        [(10,)],                     # Single-element tuple
        [(1.5, 2.5), (3, 4.5)],      # Mixed integers and floats
        [(1, "two", 3)],             # Non-numeric elements
    ]

    for test in test_cases:
        result = sum_tuple_elements(test)
        print(f"Input: {test}")
        print(f"Output: {result}")
        print("---")

def fibonacci(n):
    """
    Calculate the nth Fibonacci number using recursion.

    Args:
    n (int): The position in the Fibonacci sequence (0-indexed).

    Returns:
    int: The nth Fibonacci number.
    
    Raises:
    ValueError: If n is a negative integer.
    """
    # Handle the base case
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    elif n == 0:
        return 0  # The 0th Fibonacci number is 0
    elif n == 1:
        return 1  # The 1st Fibonacci number is 1
    
    # Recursive case: F(n) = F(n-1) + F(n-2)
    return fibonacci(n - 1) + fibonacci(n - 2)

def main():
    # Example usage of the fibonacci function
    try:
        n = 10  # Change this value to compute other Fibonacci numbers
        print(f"The {n}th Fibonacci number is: {fibonacci(n)}")
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()

def is_leap_year(year):
    """
    Determine if the specified year is a leap year.
    
    Parameters:
    year (int): The year to check.

    Returns:
    bool: True if leap year, False otherwise.
    """
    # Leap year if divisible by 4 and (not divisible by 100 or divisible by 400)
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def calculate_odd_days(year):
    """
    Calculate the number of odd days in the given year.
    
    Parameters:
    year (int): The year for which to calculate odd days.

    Returns:
    int: The number of odd days in the year.
    """
    # Determine the number of days in the year
    if is_leap_year(year):
        total_days = 366  # Leap year
    else:
        total_days = 365  # Common year
    
    # Calculate the number of odd days
    odd_days = total_days % 7
    return odd_days

def main():
    # Example usage of the function
    year = 2024  # Example year
    odd_days = calculate_odd_days(year)
    print(f"The number of odd days in the year {year} is: {odd_days}")

if __name__ == "__main__":
    main()

def toggle_first_last_bits(num: int) -> int:
    """
    Toggles the first and last bits of a given integer.

    Parameters:
    num (int): The input integer whose bits are to be toggled.

    Returns:
    int: The modified integer with the first and last bits toggled.
    """
    # Edge case: If the number is 0, toggling first and last bits will result in 1
    if num == 0:
        return 1

    # Determine the number of bits in the number
    num_bits = num.bit_length()

    # Toggle the first bit (MSB)
    # Create a mask with the first bit set (1 shifted left by (num_bits - 1))
    first_bit_mask = 1 << (num_bits - 1)
    num ^= first_bit_mask  # XOR to toggle the first bit

    # Toggle the last bit (LSB)
    # Create a mask with the last bit set (1)
    last_bit_mask = 1
    num ^= last_bit_mask  # XOR to toggle the last bit

    return num


# Test cases
if __name__ == "__main__":
    test_numbers = [
        0,          # Edge case: 0
        1,          # Edge case: 1
        5,          # Binary: 101
        10,         # Binary: 1010
        255,        # Binary: 11111111
        123456789   # Large number
    ]

    for num in test_numbers:
        result = toggle_first_last_bits(num)
        print(f"Input: {num} (Binary: {bin(num)})")
        print(f"Output: {result} (Binary: {bin(result)})")
        print("---")


if __name__ == "__main__":
    pass
