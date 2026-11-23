from sklearn.preprocessing import StandardScaler
import joblib
import json
from sklearn.pipeline import Pipeline
import sys
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import math


def sum_digits(n):
    if n != 0:
        return n % 10 + sum_digits(int(n / 10))
    else:
        return 0

def find_kth(arr1, arr2, m, n, k):
    sorted1 = [0] * (m + n)
    i = 0
    j = 0
    d = 0

    # Merge the two arrays until one is exhausted
    while (i < m and j < n):
        if (arr1[i] < arr2[j]):
            sorted1[d] = arr1[i]
            i += 1
        else:
            sorted1[d] = arr2[j]
            j += 1
        d += 1

    # Add remaining elements from arr1, if any
    while (i < m):
        sorted1[d] = arr1[i]
        i += 1
        d += 1

    # Add remaining elements from arr2, if any
    while (j < n):
        sorted1[d] = arr2[j]
        j += 1
        d += 1

    # Return the k-th element
    return sorted1[k - 1]

def arc_length(d, a):
    pi = 22 / 7
    if a >= 360:
        return None
    angle_ratio = a / 360
    circumference = pi * d
    arclength = circumference * angle_ratio
    return arclength

def length_Of_Last_Word(a):
    x = a.strip()
    l = 0
    for i in range(len(x)):
        if x[i] != " ":
            l += 1
        else:
            l = 0
    return l

def unique_Element(arr, n):
    if len(set(arr)) == 1:
        return 'YES'
    else:
        return 'NO'

def merge(a, b):
    c = []
    while len(a) > 0 and len(b) > 0:
        if a[0] < b[0]:
            c.append(a[0])
            a.pop(0)
        else:
            c.append(b[0])
            b.pop(0)
    if len(a) == 0:
        c.extend(b)
    else:
        c.extend(a)
    return c

def merge_sort(x):
    if len(x) <= 1:
        return x
    middle = len(x) // 2
    b = merge_sort(x[middle:])
    a = merge_sort(x[:middle])
    return merge(a, b)

def all_Characters_Same(s):
    n = len(s)
    first_char = s[0]
    
    for i in range(1, n):
        if s[i] != first_char:
            return False
    
    return True

def number_of_substrings(input_string):
    # Calculate the length of the string
    length = len(input_string)
    # Compute the total number of substrings
    total_substrings = (length * (length + 1)) // 2
    return total_substrings

from collections import OrderedDict

def remove_duplicate(string):
    # Split the string into words
    words = string.split()
    # Create an OrderedDict to remove duplicates while preserving order
    unique_words = OrderedDict((w, w) for w in words)
    # Join the unique words back into a string
    result = ' '.join(unique_words.keys())
    return result

import re

def match_pattern(s: str) -> bool:
    """
    Check if a string matches the pattern: starts with 'a', followed by anything, and ends with 'b'.

    Parameters:
    s (str): The input string to check.

    Returns:
    bool: True if the string matches the pattern, False otherwise.
    """
    # Define the regex pattern
    pattern = r'^a.*b$'
    
    # Use re.match to check if the string matches the pattern
    if re.match(pattern, s):
        return True
    else:
        return False

# Test cases
if __name__ == "__main__":
    test_cases = [
        "aab",       # Valid: starts with 'a', ends with 'b'
        "acb",       # Valid: starts with 'a', ends with 'b'
        "ab",        # Valid: starts with 'a', ends with 'b'
        "a123b",     # Valid: starts with 'a', ends with 'b'
        "b",         # Invalid: does not start with 'a'
        "a",         # Invalid: does not end with 'b'
        "abc",       # Invalid: does not end with 'b'
        "aabb",      # Valid: starts with 'a', ends with 'b'
        "",          # Invalid: empty string
        "a b",       # Valid: starts with 'a', ends with 'b' (space in between)
    ]

    for test in test_cases:
        result = match_pattern(test)
        print(f"Input: '{test}'")
        print(f"Matches pattern: {result}")
        print("---")

def rotate_left(lst: list, n: int) -> list:
    """
    Rotate a list to the left by a specified number of items.

    Parameters:
    lst (list): The list to be rotated.
    n (int): The number of items to rotate the list by.

    Returns:
    list: The rotated list.

    Example:
    >>> rotate_left([1, 2, 3, 4, 5], 2)
    [3, 4, 5, 1, 2]
    """
    # Handle edge cases: empty list or n is 0
    if not lst or n == 0:
        return lst

    # Normalize n to handle cases where n is larger than the list length
    n = n % len(lst)

    # Rotate the list using slicing
    return lst[n:] + lst[:n]

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3, 4, 5], 2),  # Normal case
        ([1, 2, 3, 4, 5], 7),  # n larger than list length
        ([], 3),               # Empty list
        ([1, 2, 3], 0),        # n is 0
        ([1, 2, 3], 3),        # n equals list length
        ([1, 2, 3], -1)        # Negative n (invalid, but handled)
    ]

    for lst, n in test_cases:
        result = rotate_left(lst, n)
        print(f"Input: {lst}, Rotate by: {n}")
        print(f"Rotated list: {result}")
        print("---")


if __name__ == "__main__":
    pass
