from sklearn.neighbors import KNeighborsClassifier
import matplotlib.pyplot as plt
import os
import pandas as pd
from collections import Counter
import math
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import sys
import json


import re

def find_string_match(input_text):
    pattern = r'^\w+'
    if re.match(pattern, input_text):
        return 'Match found!'
    else:
        return 'No match!'

def calculate_pairwise_xor_sum(arr, n):
    total = 0
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            total += (arr[i] ^ arr[j])
            j += 1
        i += 1
    return total

def check_profit_loss(actual_cost, sale_amount):
    return sale_amount == actual_cost

def largest_subset(arr, size):
    dp = [1] * size  # Initialize dp array with 1s
    for i in range(size - 2, -1, -1):
        max_val = 0
        j = i + 1
        while j < size:
            if arr[j] % arr[i] == 0 or arr[i] % arr[j] == 0:
                max_val = max(max_val, dp[j])
            j += 1
        dp[i] = 1 + max_val
    return max(dp)

def create_matrix(rows, cols):
    matrix = []
    row = 0
    while row < rows:
        temp_row = []
        col = 0
        while col < cols:
            temp_row.append(row * col)
            col += 1
        matrix.append(temp_row)
        row += 1
    return matrix

def duplicate_tuples(input_tuple, count):
    """
    Repeat the input tuple a specified number of times.
    :param input_tuple: The tuple to be repeated
    :param count: The number of times to repeat the tuple
    :return: A tuple containing the repeated tuples
    """
    result = tuple([input_tuple] * count)
    return result

def check_bits_in_range(n, l, r):
    mask = (1 << r) - (1 << (l - 1))
    masked_value = n & mask
    return masked_value == mask

def jacobsthal_lucas(n):
    if n == 0:
        return 2
    elif n == 1:
        return 1
    else:
        prev_prev = 2
        prev = 1
        for _ in range(2, n + 1):
            current = prev + 2 * prev_prev
            prev_prev = prev
            prev = current
        return prev

def is_Power_Of_Two(x):
    if x == 0:
        return False
    while x != 1:
        if x % 2 != 0:
            return False
        x = x // 2
    return True

def differ_At_One_Bit_Pos(a, b):
    xor_result = a ^ b
    return is_Power_Of_Two(xor_result)

def is_Perfect_Square(n):
    for i in range(1, int(n ** 0.5) + 1):
        if i * i == n:
            return True
    return False

def count_Odd_Squares(n, m):
    count = 0
    for i in range(int((n-1)**0.5) + 1, int(m**0.5) + 1):
        if i % 2 != 0:
            count += 1
    return count

def binary_tuple_to_decimal(binary_tuple):
    decimal_value = 0
    for bit in binary_tuple:
        decimal_value = (decimal_value << 1) | bit
    return str(decimal_value)

def check_sequence_type(sequence):
    differences = []
    for i in range(1, len(sequence)):
        differences.append(sequence[i] - sequence[i - 1])
    
    if all(diff == differences[0] for diff in differences):
        return "Linear Sequence"
    else:
        return "Non Linear Sequence"

def digit_distance(num1, num2):
    """
    Calculate the digit distance between two integers.
    
    Parameters:
    num1 (int): The first integer.
    num2 (int): The second integer.
    
    Returns:
    int: The digit distance between num1 and num2.
    """
    # Convert the integers to strings to access individual digits
    str_num1 = str(num1)
    str_num2 = str(num2)
    
    # Pad the shorter number with leading zeros
    max_length = max(len(str_num1), len(str_num2))
    str_num1 = str_num1.zfill(max_length)
    str_num2 = str_num2.zfill(max_length)
    
    # Initialize the digit distance
    distance = 0
    
    # Calculate the absolute differences for each digit
    for digit1, digit2 in zip(str_num1, str_num2):
        distance += abs(int(digit1) - int(digit2))
    
    return distance

def main():
    # Example usage
    number1 = 1234
    number2 = 4321
    result = digit_distance(number1, number2)
    print(f"The digit distance between {number1} and {number2} is: {result}")

if __name__ == "__main__":
    main()

def is_subset_sum(arr: list, target_sum: int) -> bool:
    """
    Determines if there is a subset of the given array that sums up to the target sum.

    Parameters:
    arr (list): A list of integers (the given set).
    target_sum (int): The target sum to be achieved.

    Returns:
    bool: True if a subset exists, False otherwise.
    """
    # Edge case: If the target sum is 0, an empty subset always satisfies the condition
    if target_sum == 0:
        return True

    # Edge case: If the array is empty and the target sum is not 0, no subset exists
    if not arr and target_sum != 0:
        return False

    # Initialize a DP table where dp[i][j] will be True if a subset of the first i elements sums to j
    n = len(arr)
    dp = [[False] * (target_sum + 1) for _ in range(n + 1)]

    # Base case: A sum of 0 can always be achieved with an empty subset
    for i in range(n + 1):
        dp[i][0] = True

    # Fill the DP table
    for i in range(1, n + 1):
        for j in range(1, target_sum + 1):
            # If the current element is greater than the target sum, exclude it
            if arr[i - 1] > j:
                dp[i][j] = dp[i - 1][j]
            else:
                # Include or exclude the current element
                dp[i][j] = dp[i - 1][j] or dp[i - 1][j - arr[i - 1]]

    # The answer will be in the bottom-right corner of the DP table
    return dp[n][target_sum]


# Example usage
if __name__ == "__main__":
    test_cases = [
        ([3, 34, 4, 12, 5, 2], 9),  # True (4 + 5 = 9)
        ([1, 2, 3, 4, 5], 10),      # True (1 + 2 + 3 + 4 = 10)
        ([1, 2, 3, 4, 5], 16),      # False (No subset sums to 16)
        ([], 0),                    # True (Empty subset sums to 0)
        ([1], 1),                   # True (Single element equals the target)
        ([1, 2, 3], 7)              # False (No subset sums to 7)
    ]

    for arr, target_sum in test_cases:
        result = is_subset_sum(arr, target_sum)
        print(f"Array: {arr}, Target Sum: {target_sum} -> Subset Exists: {result}")


if __name__ == "__main__":
    pass
