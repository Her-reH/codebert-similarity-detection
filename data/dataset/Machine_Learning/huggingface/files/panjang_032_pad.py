import pandas as pd
import math
from sklearn.preprocessing import StandardScaler
import numpy as np
import sys
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from collections import Counter
from sklearn.ensemble import RandomForestClassifier


def validate_string(input_str):
    rules = [
        lambda input_str: any(char.isupper() for char in input_str) or 'String must have 1 upper case character.',
        lambda input_str: any(char.islower() for char in input_str) or 'String must have 1 lower case character.',
        lambda input_str: any(char.isdigit() for char in input_str) or 'String must have 1 number.',
        lambda input_str: len(input_str) >= 7 or 'String length should be at least 8.',
    ]
    validation_results = [rule for rule in [check(input_str) for check in rules] if rule != True]
    if not validation_results:
        validation_results.append('Valid string.')
    return validation_results

def find_minimum(numbers):
    minimum = min(num for num in numbers if isinstance(num, int))
    return minimum

def add_lists(list_a, list_b):
    result = [list_a[j] + list_b[j] for j in range(len(list_a))]
    return result

def check_isomorphic(s1, s2):
    map_s1 = {}
    map_s2 = {}
    for idx, char in enumerate(s1):
        map_s1[char] = map_s1.get(char, []) + [idx]
    for idx, char in enumerate(s2):
        map_s2[char] = map_s2.get(char, []) + [idx]
    if sorted(map_s1.values()) == sorted(map_s2.values()):
        return True
    else:
        return False

def calculate_dealnnoy(row, col):
    if (col == 0 or row == 0):
        return 1
    return calculate_dealnnoy(col - 1, row) + calculate_dealnnoy(col - 1, row - 1) + calculate_dealnnoy(col, row - 1)

import heapq as hp

def find_largest_elements(values, count):
    top_elements = hp.nlargest(count, values)
    return top_elements

def calculate_Set_Bits(num):  
    num += 1  
    power = 2  
    count = num // 2  
    while power <= num:  
        pairs = num // power  
        count += (pairs // 2) * power  
        if pairs & 1:  
            count += (num % power)  
        else:  
            count += 0  
        power <<= 1  
    return count

def babylonian_sqrt(n: float, tolerance: float = 1e-10) -> float:
    """
    Compute the square root of a number using the Babylonian method.

    Parameters:
    n (float): The number to compute the square root of. Must be non-negative.
    tolerance (float): The precision tolerance for the result. Default is 1e-10.

    Returns:
    float: The computed square root of n.

    Raises:
    ValueError: If n is negative.
    """
    # Handle edge case: negative input
    if n < 0:
        raise ValueError("Cannot compute square root of a negative number.")

    # Handle edge case: zero input
    if n == 0:
        return 0

    # Initial guess for the square root
    guess = n / 2.0

    # Iterate until the difference between guesses is within the tolerance
    while True:
        next_guess = 0.5 * (guess + n / guess)  # Babylonian formula
        if abs(next_guess - guess) < tolerance:  # Check for convergence
            return next_guess
        guess = next_guess  # Update guess for the next iteration


# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        25,  # Perfect square
        2,   # Irrational square root
        0,   # Edge case: zero
        1,   # Edge case: one
        1e6, # Large number
    ]

    for num in test_cases:
        try:
            result = babylonian_sqrt(num)
            print(f"Square root of {num} is approximately {result}")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    pass
