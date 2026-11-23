import os
import json
from sklearn.pipeline import Pipeline
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import math
from pathlib import Path
from sklearn.neighbors import KNeighborsClassifier


import math

def calculate_tetrahedron_volume(edge_length):
    """
    Calculate the volume of a regular tetrahedron using a different approach.
    :param edge_length: The length of the edge of the tetrahedron
    :return: The volume of the tetrahedron, rounded to 2 decimal places
    """
    # Using the formula: Volume = (edge_length^3) / (6 * sqrt(2))
    # Rewriting the logic to use exponentiation and division separately
    numerator = edge_length ** 3
    denominator = 6 * math.sqrt(2)
    volume = numerator / denominator
    return round(volume, 2)

def calculate_average(values):
    """
    Calculate the average of a list of numbers using the built-in sum function.
    :param values: List of numbers
    :return: The average of the numbers
    """
    return sum(values) / len(values) if values else 0

def and_tuples(tuple1, tuple2):
    """
    Perform element-wise AND operation on two tuples.
    :param tuple1: First tuple of integers
    :param tuple2: Second tuple of integers
    :return: Tuple with element-wise AND results
    """
    result = []
    for i in range(len(tuple1)):
        result.append(tuple1[i] & tuple2[i])
    return tuple(result)

def is_empty(dictionary):
    """
    Check if a dictionary is empty.
    :param dictionary: The dictionary to check
    :return: True if the dictionary is empty, False otherwise
    """
    return not dictionary

def longest_common_subsequence(A, B, C, len_A, len_B, len_C):
    # Create a memoization table to store intermediate results
    memo = [[[0] * (len_C + 1) for _ in range(len_B + 1)] for _ in range(len_A + 1)]
    
    # Iterate through each character of the strings
    for i in range(1, len_A + 1):
        for j in range(1, len_B + 1):
            for k in range(1, len_C + 1):
                # If characters match, increment the value from the previous diagonal
                if A[i - 1] == B[j - 1] == C[k - 1]:
                    memo[i][j][k] = memo[i - 1][j - 1][k - 1] + 1
                else:
                    # Otherwise, take the maximum value from the adjacent cells
                    memo[i][j][k] = max(memo[i - 1][j][k], memo[i][j - 1][k], memo[i][j][k - 1])
    
    # Return the value at the bottom-right corner of the table
    return memo[len_A][len_B][len_C]

def max_product(arr):
    """
    Find the pair of numbers in the array with the maximum product.
    :param arr: List of numbers
    :return: Tuple of the two numbers with the maximum product
    """
    if len(arr) < 2:
        return None
    
    # Sort the array to find the two largest or two smallest numbers
    sorted_arr = sorted(arr)
    
    # The maximum product can be either the product of the two largest numbers
    # or the product of the two smallest numbers (if both are negative)
    product1 = sorted_arr[-1] * sorted_arr[-2]  # Two largest
    product2 = sorted_arr[0] * sorted_arr[1]    # Two smallest
    
    # Return the pair with the larger product
    if product1 > product2:
        return sorted_arr[-1], sorted_arr[-2]
    else:
        return sorted_arr[0], sorted_arr[1]

import math

def calculate_cylinder_lateral_area(radius, height):
    """
    Calculate the lateral surface area of a cylinder using a different approach.
    :param radius: The radius of the cylinder
    :param height: The height of the cylinder
    :return: The lateral surface area
    """
    circumference = 2 * math.pi * radius
    lateral_area = circumference * height
    return lateral_area

import re

def find_z_in_word(text):
    """
    Check if the letter 'z' appears in the middle of a word.
    :param text: The input string to search
    :return: 'Found a match!' if 'z' is found in the middle of a word, otherwise 'Not matched!'
    """
    # Use a regular expression to find 'z' not at the start or end of a word
    match = re.search(r'(?<=\w)z(?=\w)', text)
    return 'Found a match!' if match else 'Not matched!'

def find_triplet_array(arr, target_sum):
    """
    Find a triplet in the array that sums up to the target value.
    :param arr: The input array of integers
    :param target_sum: The target sum to find
    :return: The triplet if found, otherwise False
    """
    arr.sort()  # Sort the array to use the two-pointer technique
    n = len(arr)
    
    for i in range(n - 2):  # Iterate through the array
        left = i + 1
        right = n - 1
        
        while left < right:
            current_sum = arr[i] + arr[left] + arr[right]
            
            if current_sum == target_sum:
                return arr[i], arr[left], arr[right]
            elif current_sum < target_sum:
                left += 1  # Move the left pointer to increase the sum
            else:
                right -= 1  # Move the right pointer to decrease the sum
                
    return False

def divide_list(input_list, split_index):
    """
    Splits a list into two parts at the specified index.
    :param input_list: The list to be split
    :param split_index: The index at which to split the list
    :return: A tuple containing the two parts of the list
    """
    first_part = []
    second_part = []
    for i, item in enumerate(input_list):
        if i < split_index:
            first_part.append(item)
        else:
            second_part.append(item)
    return first_part, second_part

def bell_Number(n):
    """
    Calculate the nth Bell number using a different approach.
    :param n: The index of the Bell number to calculate
    :return: The nth Bell number
    """
    from math import comb

    if n == 0:
        return 1

    bell = [0] * (n + 1)
    bell[0] = 1

    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += comb(i - 1, j) * bell[j]

    return bell[n]

def count_ways(num):
    """
    Calculate the number of ways to reach a given number using steps of 1 and 2.
    :param num: The target number
    :return: The number of ways to reach the target
    """
    if num < 0:
        return 0
    elif num == 0 or num == 1:
        return 1
    # Use dynamic programming to avoid recursion
    dp = [0] * (num + 1)
    dp[0], dp[1] = 1, 1
    for i in range(2, num + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[num]

import re

def remove_uppercase(input_string):
    """
    Remove all uppercase letters from the input string.
    :param input_string: The string to process
    :return: The string with uppercase letters removed
    """
    def filter_uppercase(text):
        return ''.join([char for char in text if not char.isupper()])
    
    return filter_uppercase(input_string)

def get_min_max_elements(input_tuple, k):
    """
    Extract the k smallest and k largest elements from a tuple.
    :param input_tuple: The input tuple of numbers
    :param k: The number of smallest and largest elements to extract
    :return: A tuple containing the k smallest and k largest elements
    """
    sorted_list = sorted(input_tuple)
    min_elements = sorted_list[:k]
    max_elements = sorted_list[-k:]
    return tuple(min_elements + max_elements)

def combination_mod_p(n, r, p):
    """
    Calculate the binomial coefficient C(n, r) modulo p using a different approach.
    :param n: Total number of items
    :param r: Number of items to choose
    :param p: Modulo value
    :return: C(n, r) % p
    """
    if r > n - r:
        r = n - r
    
    # Initialize a list to store intermediate results
    dp = [0] * (r + 1)
    dp[0] = 1  # Base case: C(n, 0) = 1
    
    # Iterate through all numbers from 1 to n
    for i in range(1, n + 1):
        # Update the dp array in reverse to avoid overwriting
        for j in range(min(i, r), 0, -1):
            dp[j] = (dp[j] + dp[j - 1]) % p
    
    return dp[r]

def is_valid_triangle(side1: float, side2: float, side3: float) -> bool:
    """
    Check if a triangle is valid based on the given side lengths.

    A triangle is valid if the sum of any two sides is greater than the third side.

    Parameters:
    side1 (float): Length of the first side.
    side2 (float): Length of the second side.
    side3 (float): Length of the third side.

    Returns:
    bool: True if the triangle is valid, False otherwise.
    """
    # Check if all sides are positive
    if side1 <= 0 or side2 <= 0 or side3 <= 0:
        return False  # Sides must be positive for a valid triangle

    # Check the triangle inequality theorem
    return (side1 + side2 > side3) and (side1 + side3 > side2) and (side2 + side3 > side1)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (3, 4, 5),  # Valid triangle (right-angled)
        (1, 1, 3),  # Invalid triangle (1 + 1 < 3)
        (5, 5, 5),  # Valid triangle (equilateral)
        (0, 4, 5),  # Invalid triangle (side <= 0)
        (-2, 3, 4), # Invalid triangle (side <= 0)
        (10, 2, 3)  # Invalid triangle (2 + 3 < 10)
    ]

    for sides in test_cases:
        result = is_valid_triangle(*sides)
        print(f"Sides: {sides} -> Valid triangle? {result}")

def has_28_days(month: int) -> bool:
    """
    Check whether the given month number contains 28 days.

    Parameters:
    month (int): The month number (1-12).

    Returns:
    bool: True if the month has 28 days, False otherwise.
    """
    # Handle invalid input (month must be between 1 and 12)
    if month < 1 or month > 12:
        raise ValueError("Month must be a number between 1 and 12.")

    # February is the only month that can have 28 days
    return month == 2

# Example usage
if __name__ == "__main__":
    test_cases = [
        2,  # February (has 28 days)
        1,  # January (does not have 28 days)
        12, # December (does not have 28 days)
        13, # Invalid month (should raise an error)
        0   # Invalid month (should raise an error)
    ]

    for month in test_cases:
        try:
            result = has_28_days(month)
            print(f"Month {month}: {'Has 28 days' if result else 'Does not have 28 days'}")
        except ValueError as e:
            print(f"Month {month}: {e}")

def to_lower_case(input_string: str) -> str:
    """
    Converts the given string to lowercase.

    Parameters:
    input_string (str): The string to be converted to lowercase.

    Returns:
    str: The lowercase version of the input string.
    """
    # Handle edge case: if the input is not a string, raise a TypeError
    if not isinstance(input_string, str):
        raise TypeError("Input must be a string.")

    # Use Python's built-in lower() method to convert the string to lowercase
    return input_string.lower()

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        "Hello World!",  # Normal case
        "PYTHON",        # All uppercase
        "python",        # Already lowercase
        "123ABC",        # Mixed case with numbers
        "",              # Empty string
        123,             # Non-string input (should raise TypeError)
    ]

    for test in test_cases:
        try:
            result = to_lower_case(test)
            print(f"Input: {test}")
            print(f"Output: {result}")
        except TypeError as e:
            print(f"Input: {test}")
            print(f"Error: {e}")
        print("---")

def all_dicts_empty(dict_list: list) -> bool:
    """
    Check whether all dictionaries in a list are empty.

    Parameters:
    dict_list (list): A list of dictionaries to check.

    Returns:
    bool: True if all dictionaries are empty, False otherwise.
    """
    # Edge case: If the list is empty, return True (no dictionaries to check)
    if not dict_list:
        return True

    # Iterate through each dictionary in the list
    for dictionary in dict_list:
        # If any dictionary is not empty, return False
        if dictionary:
            return False

    # If all dictionaries are empty, return True
    return True

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [],                          # Empty list
        [{}],                        # Single empty dictionary
        [{}, {}, {}],                # Multiple empty dictionaries
        [{"key": "value"}],          # Single non-empty dictionary
        [{}, {"key": "value"}, {}],  # Mixed empty and non-empty dictionaries
        [{"a": 1}, {"b": 2}],        # Multiple non-empty dictionaries
    ]

    # Run tests
    for test in test_cases:
        result = all_dicts_empty(test)
        print(f"Input: {test}")
        print(f"All dictionaries empty? {result}")
        print("---")


if __name__ == "__main__":
    pass
