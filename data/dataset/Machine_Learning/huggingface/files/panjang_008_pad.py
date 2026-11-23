import os
import sys
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from pathlib import Path
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
import math


def calculate_Difference(numbers, size):  
    numbers.sort()  
    counter = 0; max_counter = 0; min_counter = size  
    for index in range(0, (size - 1)):  
        if numbers[index] == numbers[index + 1]:  
            counter += 1  
            continue  
        else:  
            max_counter = max(max_counter, counter)  
            min_counter = min(min_counter, counter)  
            counter = 0  
    return max_counter - min_counter

def multiply_elements(numbers_tuple):
    elements_list = list(numbers_tuple)
    result = 1
    for num in elements_list:
        result *= num
    return result

def calculate_median(side1, side2, altitude):
    median_value = 0.5 * (side1 + side2)
    return median_value

def verify_tuple(sequence, target_tuple):
    if target_tuple in sequence:
        return True
    else:
        return False

import re

def find_zero_one_pattern(input_text):
        regex_pattern = 'ab?'
        if re.search(regex_pattern, input_text):
                return 'Found a match!'
        else:
                return 'Not matched!'

def find_max_pair_sum_with_diff_less_than_limit(numbers, size, limit):
    numbers.sort()
    memo = [0] * size
    memo[0] = 0
    for idx in range(1, size):
        memo[idx] = memo[idx - 1]
        if (numbers[idx] - numbers[idx - 1] < limit):
            if (idx >= 2):
                memo[idx] = max(memo[idx], memo[idx - 2] + numbers[idx] + numbers[idx - 1])
            else:
                memo[idx] = max(memo[idx], numbers[idx] + numbers[idx - 1])
    return memo[size - 1]

class Duo(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y

def longest_chain_length(pairs, size):
    maximum = 0
    chain_lengths = [1 for _ in range(size)]
    
    for i in range(1, size):
        for j in range(0, i):
            if (pairs[i].x > pairs[j].y and
                chain_lengths[i] < chain_lengths[j] + 1):
                chain_lengths[i] = chain_lengths[j] + 1
    
    for i in range(size):
        if maximum < chain_lengths[i]:
            maximum = chain_lengths[i]
    
    return maximum

import cmath

def calculate_phase(real_part, imaginary_part):
    complex_num = complex(real_part, imaginary_part)
    phase_angle = cmath.phase(complex_num)
    return phase_angle

import re

def clean_string(input_text):
    regex_pattern = re.compile('[\W_]+')
    return regex_pattern.sub('', input_text)

def calculate_product(begin, finish):
    product = 1
    for num in range(begin, finish + 1):
        product *= num
    return product

def square_sum(total):
    return int(calculate_product(total + 1, 2 * total) / calculate_product(1, total))

def find_maximum(num1: int | float, num2: int | float) -> int | float:
    """
    Find the maximum of two numbers.

    Parameters:
    num1 (int | float): The first number.
    num2 (int | float): The second number.

    Returns:
    int | float: The maximum of the two numbers.
    """
    # Use the built-in max function to find the maximum of the two numbers
    return max(num1, num2)

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        (3, 5),          # Positive integers
        (-1, -5),        # Negative integers
        (0, 0),          # Both numbers are zero
        (3.5, 2.7),      # Floating-point numbers
        (-3.2, 1.8),     # One negative, one positive
        (10, 10)         # Both numbers are equal
    ]

    for num1, num2 in test_cases:
        result = find_maximum(num1, num2)
        print(f"Maximum of {num1} and {num2} is: {result}")

def decode_run_length(encoded_list: list) -> list:
    """
    Decodes a run-length encoded list.

    Run-length encoding is a compression technique where consecutive elements
    are replaced by a single element followed by its count. For example:
    [3, 'a', 2, 'b'] decodes to ['a', 'a', 'a', 'b', 'b'].

    Parameters:
    encoded_list (list): A run-length encoded list where elements alternate
                         between counts and values.

    Returns:
    list: The decoded list.
    """
    decoded_list = []  # Initialize an empty list to store the decoded result

    # Iterate through the encoded list in steps of 2 (count, value)
    for i in range(0, len(encoded_list), 2):
        count = encoded_list[i]  # Get the count of the current element
        value = encoded_list[i + 1]  # Get the value to be repeated

        # Append the value to the decoded list 'count' times
        decoded_list.extend([value] * count)

    return decoded_list


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [3, 'a', 2, 'b'],  # Normal case
        [1, 'x', 4, 'y'],  # Single occurrence and multiple occurrences
        [0, 'z', 3, 'w'],  # Zero occurrences
        [2, 5],            # Non-string values
        [],                # Empty list
        [3, 'a']           # Single pair
    ]

    for test in test_cases:
        result = decode_run_length(test)
        print(f"Input: {test}")
        print(f"Decoded: {result}")
        print("---")


if __name__ == "__main__":
    pass
