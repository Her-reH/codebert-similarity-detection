import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from collections import Counter
import json
from pathlib import Path
import random
from sklearn.neighbors import KNeighborsClassifier
import sys
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split


def Sum_of_Inverse_Divisors(N, Sum):
    divisor = float(N)
    total = float(Sum)
    result = total / divisor
    return round(result, 2)

def interleave_lists(list1, list2, list3):
    combined = []
    for a, b, c in zip(list1, list2, list3):
        combined.append(a)
        combined.append(b)
        combined.append(c)
    return combined

def first_Element(arr, n, k):
    count_map = {}
    
    # First loop: Count occurrences of each element
    for i in range(n):
        if arr[i] in count_map:
            count_map[arr[i]] += 1
        else:
            count_map[arr[i]] = 1
    
    # Second loop: Find the first element with count equal to k
    for i in range(n):
        if count_map[arr[i]] == k:
            return arr[i]
    
    # If no such element is found, return -1
    return -1

def last(arr, x, n):
    res = -1
    low = 0
    high = n - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        if arr[mid] < x:
            low = mid + 1
        elif arr[mid] > x:
            high = mid - 1
        else:
            res = mid
            low = mid + 1
    
    return res

def perimeter(diameter, height):
    # Calculate the perimeter by adding diameter and height, then doubling the result
    total = diameter + height
    return total * 2

def min_Swaps(s1, s2):
    # Initialize counters for mismatched bits
    c0 = 0
    c1 = 0
    
    # Iterate through the strings to count mismatches
    for i in range(len(s1)):
        if s1[i] == '0' and s2[i] == '1':
            c0 += 1
        elif s1[i] == '1' and s2[i] == '0':
            c1 += 1
    
    # Calculate the base result
    result = c0 // 2 + c1 // 2
    
    # Determine the final result based on the parity of c0 and c1
    if c0 % 2 == 0 and c1 % 2 == 0:
        return result
    elif (c0 + c1) % 2 == 0:
        return result + 2
    else:
        return -1

def replace_blank(str1, char):
    # Create a new string by replacing spaces with the specified character
    modified_str = str1.replace(' ', char)
    # Return the modified string
    return modified_str

import re

def match_num(string):
    pattern = re.compile(r"^5")
    if pattern.match(string):
        return True
    return False

def volume_cylinder(r, h):
    # Calculate the square of the radius first
    radius_squared = r * r
    # Multiply by height and pi to get the volume
    volume = 3.1415 * radius_squared * h
    return volume

def median_numbers(a, b, c):
    if a <= b:
        if a >= c:
            median = a
        elif b <= c:
            median = b
        else:
            median = c
    else:
        if a <= c:
            median = a
        elif b >= c:
            median = b
        else:
            median = c
    return median

def max_of_nth(test_list, N):
    # Extract the Nth element from each sublist
    elements = [sub[N] for sub in test_list]
    # Find the maximum value among the extracted elements
    res = max(elements)
    return res

def surfacearea_cylinder(r, h):
    # Calculate the area of the two circular bases
    base_area = 2 * 3.1415 * r * r
    # Calculate the area of the side (rectangle)
    side_area = 2 * 3.1415 * r * h
    # Sum the areas to get the total surface area
    surfacearea = base_area + side_area
    return surfacearea

def count_first_elements(test_tup):
    count = 0
    for ele in test_tup:
        if isinstance(ele, tuple):
            break
        count += 1
    return count

def find_smallest_missing_number(arr: list) -> int:
    """
    Find the smallest missing positive integer in the given array.

    Parameters:
    arr (list): A list of integers.

    Returns:
    int: The smallest missing positive integer.
    """
    # Handle edge case: empty array
    if not arr:
        return 1

    # Use a set for O(1) lookups
    num_set = set(arr)

    # Iterate from 1 to len(arr) + 1 to find the smallest missing number
    for i in range(1, len(arr) + 2):
        if i not in num_set:
            return i

    # This line is technically unreachable, but added for completeness
    return len(arr) + 1

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3, 4],        # Expected: 5
        [3, 4, -1, 1],       # Expected: 2
        [7, 8, 9, 11, 12],   # Expected: 1
        [],                  # Expected: 1
        [1],                 # Expected: 2
        [2, 3, 7, 6, 8, -1, -10, 15],  # Expected: 1
        [1, 1, 2, 2, 3, 3]   # Expected: 4
    ]

    for test in test_cases:
        result = find_smallest_missing_number(test)
        print(f"Input: {test}")
        print(f"Smallest missing number: {result}")
        print("---")

def sum_of_fourth_power_odds(n: int) -> int:
    """
    Calculate the sum of the fourth power of the first n odd natural numbers.

    Parameters:
    n (int): The number of odd natural numbers to consider.

    Returns:
    int: The sum of the fourth power of the first n odd natural numbers.
          Returns 0 if n is 0 or negative.
    """
    # Handle invalid inputs
    if not isinstance(n, int) or n < 0:
        raise ValueError("Input must be a non-negative integer.")

    # Initialize the sum
    total_sum = 0

    # Generate the first n odd numbers and calculate their fourth power
    for i in range(1, 2 * n, 2):  # Odd numbers: 1, 3, 5, ..., (2n-1)
        total_sum += i**4  # Add the fourth power of the current odd number

    return total_sum

# Test cases
if __name__ == "__main__":
    # Test case 1: Normal case
    print(sum_of_fourth_power_odds(3))  # 1^4 + 3^4 + 5^4 = 1 + 81 + 625 = 707

    # Test case 2: Edge case (n = 0)
    print(sum_of_fourth_power_odds(0))  # 0

    # Test case 3: Edge case (n = 1)
    print(sum_of_fourth_power_odds(1))  # 1^4 = 1

    # Test case 4: Invalid input (n = -5)
    try:
        print(sum_of_fourth_power_odds(-5))
    except ValueError as e:
        print(e)  # Input must be a non-negative integer.

    # Test case 5: Invalid input (n = 2.5)
    try:
        print(sum_of_fourth_power_odds(2.5))
    except ValueError as e:
        print(e)  # Input must be a non-negative integer.


if __name__ == "__main__":
    pass
