from sklearn.neighbors import KNeighborsClassifier
import pandas as pd
import joblib
import sys
from sklearn.model_selection import train_test_split
import numpy as np
from pathlib import Path
import math
import os
from sklearn.pipeline import Pipeline


def find_squares(start, end):
    squares = []
    for num in range(start, end + 1):
        for k in range(1, int(num ** 0.5) + 1):
            if k * k == num:
                squares.append(num)
                break
    return squares

def calculate_Last_Digit(X, Y):
    result = 1
    if X == Y:
        return 1
    elif Y - X >= 5:
        return 0
    else:
        current = X + 1
        while current <= Y:
            result = (result * (current % 10)) % 10
            current += 1
        return result % 10

def decimal_to_Octal(deciNum):
    octalNum = 0
    countval = 1
    while deciNum > 0:
        octalNum += (deciNum % 8) * countval
        deciNum = deciNum // 8
        countval *= 10
    return octalNum

def convert_string_to_list(input_string):
    """
    Converts a string into a list of words.
    :param input_string: The string to be converted
    :return: A list of words from the string
    """
    word_list = []
    current_word = ""
    for char in input_string:
        if char == " ":
            if current_word:
                word_list.append(current_word)
                current_word = ""
        else:
            current_word += char
    if current_word:
        word_list.append(current_word)
    return word_list

def Verify_Solution(x, y, z):
    return "Yes" if 2 * y ** 2 == 9 * x * z else "No"

def find_max_product(nums):
    if len(nums) < 2:
        return "No pairs exists"
    
    max_pair = (nums[0], nums[1])
    i = 0
    while i < len(nums):
        j = i + 1
        while j < len(nums):
            if nums[i] * nums[j] > max_pair[0] * max_pair[1]:
                max_pair = (nums[i], nums[j])
            j += 1
        i += 1
    return max_pair

def is_armstrong(num):
    total = 0
    digits = len(str(num))
    temp_num = num

    for _ in range(digits):
        remainder = temp_num % 10
        total += remainder ** digits
        temp_num = temp_num // 10

    return num == total

def calculate_directrix(a, b, c):
    # Calculate the directrix of a parabola using a different approach
    intermediate = (b ** 2) + 1
    directrix = c - (intermediate * 4 * a)
    return int(directrix)

import re

def validate_ip(ip_address):
    """
    Validate an IP address using a regular expression.
    :param ip_address: The IP address to validate
    :return: A string indicating whether the IP is valid or invalid
    """
    ip_pattern = r'^(25[0-5]|2[0-4][0-9]|[0-1]?[0-9]{1,2})\.' \
                 r'(25[0-5]|2[0-4][0-9]|[0-1]?[0-9]{1,2})\.' \
                 r'(25[0-5]|2[0-4][0-9]|[0-1]?[0-9]{1,2})\.' \
                 r'(25[0-5]|2[0-4][0-9]|[0-1]?[0-9]{1,2})$'
    
    if re.match(ip_pattern, ip_address):
        return "Valid IP address"
    return "Invalid IP address"

def sum_negativenum(nums):
    total = 0
    for num in nums:
        if num < 0:
            total += num
    return total

def sort_dict_item(test_dict):
    sorted_keys = sorted(test_dict.keys(), key=lambda k: k[1] * k[0])
    res = {}
    for key in sorted_keys:
        res[key] = test_dict[key]
    return res

import re

def find_pattern(text):
    pattern = 'ab{3}?'
    return 'Found a match!' if re.search(pattern, text) else 'Not matched!'

def is_subset(tuple1: tuple, tuple2: tuple) -> bool:
    """
    Check if one tuple is a subset of another tuple.

    Parameters:
    tuple1 (tuple): The tuple to check if it is a subset.
    tuple2 (tuple): The tuple to check if it contains tuple1.

    Returns:
    bool: True if tuple1 is a subset of tuple2, False otherwise.
    """
    # Convert tuples to sets for efficient subset checking
    set1 = set(tuple1)
    set2 = set(tuple2)

    # Use the built-in issubset() method to check if set1 is a subset of set2
    return set1.issubset(set2)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ((1, 2), (1, 2, 3, 4)),  # True: (1, 2) is a subset of (1, 2, 3, 4)
        ((1, 5), (1, 2, 3, 4)),  # False: 5 is not in (1, 2, 3, 4)
        ((), (1, 2, 3)),         # True: Empty tuple is a subset of any tuple
        ((1, 1, 2), (1, 2, 3)),  # True: Duplicates are handled
        ((1, 2), ()),            # False: Non-empty tuple cannot be a subset of an empty tuple
        ((1, 2), (1, 2)),        # True: Tuple is a subset of itself
    ]

    for tuple1, tuple2 in test_cases:
        result = is_subset(tuple1, tuple2)
        print(f"Is {tuple1} a subset of {tuple2}? {result}")

def has_28_days(month: str) -> bool:
    """
    Check whether the given month name contains 28 days.

    Parameters:
    month (str): The name of the month (case-insensitive).

    Returns:
    bool: True if the month has 28 days, False otherwise.
    """
    # Convert the month name to lowercase for case-insensitive comparison
    month = month.lower()

    # Months with 28 days (only February in the Gregorian calendar)
    months_with_28_days = {"february"}

    # Check if the month is in the set of months with 28 days
    return month in months_with_28_days

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        "February",  # Expected: True
        "february",  # Expected: True (case-insensitive)
        "January",   # Expected: False
        "March",     # Expected: False
        "April",     # Expected: False
        "May",       # Expected: False
        "June",      # Expected: False
        "July",      # Expected: False
        "August",    # Expected: False
        "September", # Expected: False
        "October",   # Expected: False
        "November",  # Expected: False
        "December",  # Expected: False
        "invalid",   # Expected: False (invalid month name)
    ]

    for month in test_cases:
        result = has_28_days(month)
        print(f"Month: {month} -> Has 28 days? {result}")

def left_rotate_string(s: str, d: int) -> str:
    """
    Left rotate the string `s` by `d` positions.

    Parameters:
    s (str): The input string to be rotated.
    d (int): The number of positions to rotate the string.

    Returns:
    str: The left-rotated string.
    """
    # Handle edge cases:
    # If the string is empty or rotation is 0, return the string as is
    if not s or d == 0:
        return s

    # Normalize the rotation value to handle cases where d > len(s)
    d = d % len(s)

    # Perform the left rotation:
    # Slice the string into two parts and concatenate them in reverse order
    return s[d:] + s[:d]

# Example usage
if __name__ == "__main__":
    test_cases = [
        ("abcdef", 2),  # Normal case
        ("hello", 5),   # Rotation equals string length
        ("world", 0),   # No rotation
        ("", 3),        # Empty string
        ("python", 10), # Rotation greater than string length
        ("abc", 1)      # Small string
    ]

    for s, d in test_cases:
        result = left_rotate_string(s, d)
        print(f"Input: '{s}', Rotate by {d} => Result: '{result}'")


if __name__ == "__main__":
    pass
