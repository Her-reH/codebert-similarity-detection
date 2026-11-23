import joblib
from sklearn.ensemble import RandomForestClassifier
import random
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import os
import sys
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from collections import Counter
import math
import matplotlib.pyplot as plt


import math
import sys

def sd_calc(data):
    n = len(data)
    if n <= 1:
        return 0.0
    mean, sd = avg_calc(data), 0.0
    for el in data:
        sd += (float(el) - mean)**2
    sd = math.sqrt(sd / float(n-1))
    return sd

def avg_calc(ls):
    n, mean = len(ls), 0.0
    if n <= 1:
        return ls[0]
    for el in ls:
        mean = mean + float(el)
    mean = mean / float(n)
    return mean

def remove_even(str1):
    str2 = ''
    for i in range(1, len(str1) + 1):
        if(i % 2 != 0):
            str2 = str2 + str1[i - 1]
    return str2

def sum(a, b):
    sum = 0
    for i in range(1, min(a, b)):
        if (a % i == 0 and b % i == 0):
            sum += i
    return sum

def centered_hexagonal_number(n):
    return 3 * n * (n - 1) + 1

def average_Even(n) : 
    if (n% 2!= 0) : 
        return ("Invalid Input") 
        return -1  
    sm = 0
    count = 0
    while (n>= 2) : 
        count = count+1
        sm = sm+n 
        n = n-2
    return sm // count

def tuple_to_dict(test_tup):
    res = dict(test_tup[idx : idx + 2] for idx in range(0, len(test_tup), 2))
    return (res)

def counting_sort(my_list):
    max_value = 0
    for i in range(len(my_list)):
        if my_list[i] > max_value:
            max_value = my_list[i]
    buckets = [0] * (max_value + 1)
    for i in my_list:
        buckets[i] += 1
    i = 0
    for j in range(max_value + 1):
        for a in range(buckets[j]):
            my_list[i] = j
            i += 1
    return my_list

def max_len_sub(arr, n): 
    mls = [] 
    max = 0
    for i in range(n): 
        mls.append(1) 
    for i in range(n): 
        for j in range(i): 
            if (abs(arr[i] - arr[j]) <= 1 and mls[i] < mls[j] + 1): 
                mls[i] = mls[j] + 1
    for i in range(n): 
        if (max < mls[i]): 
            max = mls[i] 
    return max

def count_rotations(arr: list) -> int:
    """
    Count the number of rotations required to generate a sorted array.

    Parameters:
    arr (list): A list of integers that is a rotated version of a sorted array.

    Returns:
    int: The number of rotations required to sort the array.
    """
    # Handle edge cases: empty array or array with one element
    if not arr or len(arr) == 1:
        return 0

    # Find the index of the smallest element (pivot point)
    left, right = 0, len(arr) - 1

    while left < right:
        mid = left + (right - left) // 2  # Avoid overflow and find middle index

        # If the middle element is greater than the rightmost element,
        # the pivot is in the right half
        if arr[mid] > arr[right]:
            left = mid + 1
        else:
            # Otherwise, the pivot is in the left half (including mid)
            right = mid

    # The index of the smallest element is the number of rotations
    return left

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        [4, 5, 6, 7, 0, 1, 2],  # Rotated 4 times
        [1, 2, 3, 4, 5],        # Already sorted (0 rotations)
        [],                     # Empty array
        [1],                    # Single element
        [3, 4, 5, 1, 2],        # Rotated 3 times
        [5, 1, 2, 3, 4]         # Rotated 1 time
    ]

    for test in test_cases:
        result = count_rotations(test)
        print(f"Input: {test}")
        print(f"Rotations required: {result}")
        print("---")

def find_smallest_number(numbers: list) -> int | None:
    """
    Find the smallest number in a list.

    Parameters:
    numbers (list): A list of integers or floats.

    Returns:
    int | float | None: The smallest number in the list, or None if the list is empty.
    """
    # Handle edge case: empty list
    if not numbers:
        return None

    # Initialize the smallest number with the first element of the list
    smallest = numbers[0]

    # Iterate through the list to find the smallest number
    for num in numbers:
        if num < smallest:
            smallest = num

    return smallest

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [3, 1, 5, 7, 4, 2],  # Normal case
        [1, 1, 1],           # All elements are the same
        [],                  # Empty list
        [42],                # Single element
        [2, 3, 3, 4],        # Duplicates present
        [-5, -3, -1, -7],    # Negative numbers
        [0.5, 0.2, 0.9]      # Floating-point numbers
    ]

    for test in test_cases:
        result = find_smallest_number(test)
        print(f"Input: {test}")
        print(f"Smallest number: {result}")
        print("---")


if __name__ == "__main__":
    pass
