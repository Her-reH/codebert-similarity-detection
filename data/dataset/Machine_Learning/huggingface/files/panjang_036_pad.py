import sys
import json
from pathlib import Path
import math
import numpy as np
from sklearn.linear_model import LogisticRegression
import random
import os
import matplotlib.pyplot as plt
import joblib
from sklearn.ensemble import RandomForestClassifier


def string_list_to_tuple(str1):
    filtered_chars = [x for x in str1 if not x.isspace()]
    result = tuple(filtered_chars)
    return result

def max_profit(price, k):
    n = len(price)
    final_profit = [[0 for x in range(n)] for y in range(k + 1)]
    
    for j in range(n):
        for i in range(1, k + 1):
            max_so_far = 0
            for x in range(j):
                curr_price = price[j] - price[x] + final_profit[i - 1][x]
                if curr_price > max_so_far:
                    max_so_far = curr_price
            final_profit[i][j] = max(final_profit[i][j - 1], max_so_far)
    
    return final_profit[k][n - 1]

import heapq

def cheap_items(items, n):
    # Use a lambda function to extract the price for comparison
    price_extractor = lambda s: s['price']
    # Find the n smallest items based on price
    selected_items = heapq.nsmallest(n, items, key=price_extractor)
    # Return the selected items
    return selected_items

import re

def remove(list):
    # Define the pattern to remove digits
    pattern = '[0-9]'
    # Process each item in the list to remove digits
    processed_list = [re.sub(pattern, '', item) for item in list]
    # Return the processed list
    return processed_list

def sort_String(input_str):
    sorted_chars = sorted(input_str)
    sorted_str = ''.join(sorted_chars)
    return sorted_str

def dict_filter(dict, n):
    filtered_dict = {}
    for key, value in dict.items():
        if value >= n:
            filtered_dict[key] = value
    return filtered_dict

def max_sum_subseq(A):
    n = len(A)
    if n == 1:
        return A[0]
    
    look_up = [None] * n
    look_up[1] = max(A[0], A[1])
    look_up[0] = A[0]
    
    for i in range(2, n):
        look_up[i] = max(A[i], look_up[i - 1])
        look_up[i] = max(look_up[i], look_up[i - 2] + A[i])
    
    return look_up[n - 1]

def first_Digit(n):
    # Loop until n is a single-digit number
    while n >= 10:
        # Divide n by 10 to reduce its digits
        n = n / 10
    # Return the integer value of the first digit
    return int(n)

def longest_common_subsequence(X, Y, m, n):
    # Base case: if either string is empty, return 0
    if m == 0 or n == 0:
        return 0
    
    # Check if the last characters match
    if X[m-1] == Y[n-1]:
        # Recursively compute the LCS for the remaining strings
        return 1 + longest_common_subsequence(X, Y, m-1, n-1)
    
    # If the last characters don't match, compute LCS for two cases:
    # 1. Exclude the last character of X
    # 2. Exclude the last character of Y
    case1 = longest_common_subsequence(X, Y, m, n-1)
    case2 = longest_common_subsequence(X, Y, m-1, n)
    
    # Return the maximum of the two cases
    return max(case1, case2)

def modular_sum(arr, n, m):
    if n > m:
        return True
    
    DP = [False] * m
    
    for i in range(n):
        if DP[0]:
            return True
        
        temp = [False] * m
        
        for j in range(m):
            if DP[j]:
                temp[(j + arr[i]) % m] = True
        
        for j in range(m):
            if temp[j]:
                DP[j] = True
        
        DP[arr[i] % m] = True
    
    return DP[0]

def is_even(num: int) -> bool:
    """
    Check if a given number is even using a bitwise operator.

    Parameters:
    num (int): The number to check.

    Returns:
    bool: True if the number is even, False otherwise.
    """
    # Use bitwise AND operator to check the least significant bit (LSB)
    # If LSB is 0, the number is even; if 1, the number is odd
    return (num & 1) == 0

# Example usage
if __name__ == "__main__":
    test_cases = [
        0,      # Edge case: smallest even number
        1,      # Edge case: smallest odd number
        10,     # Even number
        15,     # Odd number
        -2,     # Negative even number
        -3,     # Negative odd number
        1000000 # Large even number
    ]

    for num in test_cases:
        result = is_even(num)
        print(f"Number: {num} is even? {result}")

from collections import Counter

def find_max_occurrence(items: list) -> tuple:
    """
    Find the item with the maximum occurrences in a given list.

    Parameters:
    items (list): A list of items (can be of any type).

    Returns:
    tuple: A tuple containing the item with the maximum occurrences and its count.
           Returns (None, 0) if the list is empty.
    """
    # Handle edge case: empty list
    if not items:
        return None, 0

    # Use Counter to count occurrences of each item
    item_counts = Counter(items)

    # Find the item with the maximum count
    max_item, max_count = item_counts.most_common(1)[0]

    return max_item, max_count

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 3, 2, 3, 4, 3, 2],  # Normal case
        ["apple", "banana", "apple", "orange", "banana", "banana"],  # Strings
        [],  # Empty list
        [42],  # Single element
        [1, 1, 1, 1],  # All elements are the same
        ["a", "b", "c", "d", "e"],  # All elements are unique
    ]

    for test in test_cases:
        result = find_max_occurrence(test)
        print(f"Input: {test}")
        print(f"Item with max occurrences: {result[0]}, Count: {result[1]}")
        print("---")

def calculate_rectangle_area(length: float, width: float) -> float:
    """
    Calculate the area of a rectangle.

    Parameters:
    length (float): The length of the rectangle.
    width (float): The width of the rectangle.

    Returns:
    float: The area of the rectangle.

    Raises:
    ValueError: If either length or width is negative.
    """
    # Validate inputs: length and width must be non-negative
    if length < 0 or width < 0:
        raise ValueError("Length and width must be non-negative.")

    # Calculate the area using the formula: area = length * width
    area = length * width

    return area

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (5, 10),       # Normal case
        (0, 10),       # Zero length
        (5, 0),        # Zero width
        (3.5, 4.2),    # Floating-point inputs
        (-2, 5),       # Negative length (should raise error)
        (5, -3),       # Negative width (should raise error)
    ]

    for length, width in test_cases:
        try:
            area = calculate_rectangle_area(length, width)
            print(f"Rectangle with length {length} and width {width} has area: {area}")
        except ValueError as e:
            print(f"Error for length {length} and width {width}: {e}")


if __name__ == "__main__":
    pass
