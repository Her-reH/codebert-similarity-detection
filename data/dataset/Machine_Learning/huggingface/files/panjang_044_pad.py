from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import sys
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
import os
import json
import numpy as np


def answer(L, R):
    if (2 * L <= R):
        return (L, 2 * L)
    else:
        return (-1)

def sort_sublists(input_list):
    result = [sorted(x, key = lambda x:x[0]) for x in input_list]
    return result

def flatten(test_tuple):
    for tup in test_tuple:
        if isinstance(tup, tuple):
            yield from flatten(tup)
        else:
            yield tup

def count_element_freq(test_tuple):
    res = {}
    for ele in flatten(test_tuple):
        if ele not in res:
            res[ele] = 0
        res[ele] += 1
    return res

def max_sum_increasing_subseq(a, n, index, k):
    dp = [[0 for i in range(n)] 
            for i in range(n)]
    for i in range(n):
        if a[i] > a[0]:
            dp[0][i] = a[i] + a[0]
        else:
            dp[0][i] = a[i]
    for i in range(1, n):
        for j in range(n):
            if a[j] > a[i] and j > i:
                if dp[i - 1][i] + a[j] > dp[i - 1][j]:
                    dp[i][j] = dp[i - 1][i] + a[j]
                else:
                    dp[i][j] = dp[i - 1][j]
            else:
                dp[i][j] = dp[i - 1][j]
    return dp[index][k]

import re

def split_list(text):
    return (re.findall('[A-Z][^A-Z]*', text))

def re_arrange_array(arr, n):

    j = 0

    for i in range(0, n):

        if (arr[i] < 0):

            temp = arr[i]

            arr[i] = arr[j]

            arr[j] = temp

            j = j + 1

    return arr

def are_Rotations(string1, string2):
    size1 = len(string1)
    size2 = len(string2)
    temp = ''
    if size1 != size2:
        return False
    temp = string1 + string1
    if (temp.count(string2) > 0):
        return True
    else:
        return False

import re

def contains_only_allowed_chars(input_string: str) -> bool:
    """
    Check if the input string contains only allowed characters (a-z, A-Z, and 0-9).

    Parameters:
    input_string (str): The string to be checked.

    Returns:
    bool: True if the string contains only allowed characters, False otherwise.
    """
    # Define the regex pattern to match only a-z, A-Z, and 0-9
    pattern = r'^[a-zA-Z0-9]+$'
    
    # Use re.match to check if the entire string matches the pattern
    if re.match(pattern, input_string):
        return True
    else:
        return False

# Test cases to verify the function
if __name__ == "__main__":
    test_cases = [
        "Hello123",       # Valid: contains only allowed characters
        "hello_world",    # Invalid: contains an underscore
        "123456",         # Valid: contains only digits
        "Python3.8",      # Invalid: contains a period
        "",               # Edge case: empty string
        "AbCdEfGhIjKlMnOpQrStUvWxYz0123456789",  # Valid: all allowed characters
        "!@#$%^&*()",     # Invalid: contains special characters
    ]

    for test in test_cases:
        result = contains_only_allowed_chars(test)
        print(f"Input: '{test}'")
        print(f"Result: {result}")
        print("---")

def sum_of_squares_of_even_natural_numbers(n):
    """
    Calculate the sum of squares of the first n even natural numbers.

    Parameters:
    n (int): The number of even natural numbers to consider.

    Returns:
    int: The sum of squares of the first n even natural numbers.
    """
    # Check if n is a positive integer
    if n <= 0:
        return 0  # If n is 0 or negative, return 0 as there are no even numbers

    # Calculate the sum of squares of the first n natural numbers
    sum_of_squares_n = n * (n + 1) * (2 * n + 1) // 6
    
    # The sum of squares of the first n even numbers is 4 times the sum of squares of the first n natural numbers
    sum_of_squares_even = 4 * sum_of_squares_n
    
    return sum_of_squares_even

def main():
    # Example usage of the function
    n = 5  # We want to find the sum of squares of the first 5 even natural numbers
    result = sum_of_squares_of_even_natural_numbers(n)
    print(f"The sum of squares of the first {n} even natural numbers is: {result}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
