import random
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.neighbors import KNeighborsClassifier
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
import sys
import math


def verify_tuple_elements(input_tuple, elements):
    result = all(item in elements for item in input_tuple)
    return result

import cmath

def magnitude_of_complex(real_part, imaginary_part):
    complex_num = complex(real_part, imaginary_part)
    magnitude = abs(complex_num)
    return magnitude

def calculate_unique_sum(elements, size):
    elements.sort()
    total = elements[0]
    for j in range(0, size - 1):
        if (elements[j] != elements[j + 1]):
            total = total + elements[j + 1]
    return total

def maximum_Absolute_Difference(array, size): 
    smallest = array[0] 
    largest = array[0] 
    for index in range(1, size): 
        smallest = min(smallest, array[index]) 
        largest = max(largest, array[index]) 
    return (largest - smallest)

def check_decimal(value):
    import re
    decimal_pattern = re.compile(r"""^[0-9]+(\.[0-9]{1,2})?$""")
    match = decimal_pattern.search(value)
    return bool(match)

def check_unique_chars(input_str):
    for idx in range(len(input_str)):
        for next_idx in range(idx + 1, len(input_str)):
            if input_str[idx] == input_str[next_idx]:
                return False
    return True

def calculate_Squares(a, b):
    if(b < a):
        temp = a
        a = b
        b = temp
    return ((a * (a + 1) * (2 * a + 1) / 6 + (b - a) * a * (a + 1) / 2))

from collections import Counter

def count_Instances(tuple_data, list_data):
    total = 0
    for element in tuple_data:
        if element in list_data:
            total += 1
    return total

def flip_word_order(text):
    return ' '.join(reversed(text.split()))

def calculate_sum_of_natural_numbers(num):
    total = (num * (num + 1))
    return int(total)

def calculate_sum_of_even_numbers(start, end):
    return (calculate_sum_of_natural_numbers(int(end / 2)) - calculate_sum_of_natural_numbers(int((start - 1) / 2)))

def count_odd_numbers(number_list):
    odd_count = len(list(filter(lambda num: (num % 2 != 0), number_list)))
    return odd_count

from collections import deque

def validate_expression(expression):
    if len(expression) & 1:
        return False
    bracket_stack = deque()
    for character in expression:
        if character == '(' or character == '{' or character == '[':
            bracket_stack.append(character)
        if character == ')' or character == '}' or character == ']':
            if not bracket_stack:
                return False
            last_bracket = bracket_stack.pop()
            if (last_bracket == '(' and character != ')') or (last_bracket == '{' and character != '}' or (last_bracket == '[' and character != ']')):
                return False
    return not bracket_stack

from itertools import combinations_with_replacement

def generate_color_combinations(num_selections: int) -> list[tuple]:
    """
    Generate all combinations of three colors with repetitions for a specified number of selections.

    Parameters:
    num_selections (int): The number of colors to choose in each combination.

    Returns:
    list[tuple]: A list of tuples representing all possible combinations.
    """
    # Define the three colors
    colors = ["Red", "Green", "Blue"]

    # Handle edge cases
    if num_selections < 0:
        raise ValueError("Number of selections cannot be negative.")
    if num_selections == 0:
        return []

    # Generate combinations with repetitions
    combinations = list(combinations_with_replacement(colors, num_selections))

    return combinations

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [2, 0, 3, -1]  # Include edge cases

    for num in test_cases:
        try:
            result = generate_color_combinations(num)
            print(f"Number of selections: {num}")
            print(f"Combinations: {result}")
            print("---")
        except ValueError as e:
            print(f"Error for input {num}: {e}")
            print("---")

def star_number(n):
    """
    Calculate the nth star number.

    Parameters:
    n (int): The index of the star number to calculate (must be a positive integer).

    Returns:
    int: The nth star number.

    Raises:
    ValueError: If n is less than 1.
    """
    # Validate input
    if n < 1:
        raise ValueError("n must be a positive integer (greater than or equal to 1).")

    # Calculate the nth star number using the formula S(n) = 6n(n - 1) + 1
    return 6 * n * (n - 1) + 1


def main():
    # Example usage of the star_number function
    try:
        n = 5  # Change this value to compute a different star number
        result = star_number(n)
        print(f"The {n}th star number is: {result}")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
