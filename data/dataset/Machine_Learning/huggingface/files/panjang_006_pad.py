import numpy as np
from sklearn.pipeline import Pipeline
from collections import Counter
from sklearn.neighbors import KNeighborsClassifier
import random
import matplotlib.pyplot as plt
import json
from pathlib import Path
import math
from sklearn.ensemble import RandomForestClassifier
import joblib
import os


import math

def wind_chill(v, t):
    # Calculate the wind chill using the formula
    term1 = 13.12
    term2 = 0.6215 * t
    term3 = -11.37 * math.pow(v, 0.16)
    term4 = 0.3965 * t * math.pow(v, 0.16)
    
    # Combine the terms to compute wind chill
    windchill = term1 + term2 + term3 + term4
    
    # Round and return the result as an integer
    return int(round(windchill, 0))

def find_Min_Swaps(arr, n):
    # Initialize the count of swaps
    count = 0

    # Create an array to store the number of zeroes to the right of each index
    noOfZeroes = [0] * n

    # Calculate the number of zeroes to the right of each index
    noOfZeroes[n - 1] = 1 - arr[n - 1]
    for i in range(n - 2, -1, -1):
        noOfZeroes[i] = noOfZeroes[i + 1]
        if arr[i] == 0:
            noOfZeroes[i] += 1

    # Calculate the total number of swaps needed
    for i in range(n):
        if arr[i] == 1:
            count += noOfZeroes[i]

    return count

def rearrange_bigger(n):
    nums = list(str(n))
    for i in reversed(range(len(nums) - 1)):
        if nums[i] < nums[i + 1]:
            subset = nums[i:]
            next_min = min(x for x in subset if x > subset[0])
            subset.remove(next_min)
            subset.sort()
            nums[i:] = [next_min] + subset
            return int("".join(nums))
    return False

def super_seq(X, Y, m, n):
    # Handle the case where Y is empty
    if not n:
        return m
    
    # Handle the case where X is empty
    if not m:
        return n
    
    # Check if the last characters of X and Y match
    if X[m - 1] == Y[n - 1]:
        # Recursively compute the super sequence length
        return 1 + super_seq(X, Y, m - 1, n - 1)
    
    # Compute the minimum super sequence length by considering both possibilities
    option1 = super_seq(X, Y, m - 1, n)
    option2 = super_seq(X, Y, m, n - 1)
    return 1 + min(option1, option2)

def area_trapezium(base1, base2, height):
    # Calculate the sum of the two bases
    sum_of_bases = base1 + base2
    # Multiply the sum by the height and then by 0.5
    area = sum_of_bases * height * 0.5
    # Return the computed area
    return area

def Total_Hamming_Distance(n):
    sum = 0
    i = 1
    while (n // i > 0):
        sum = sum + n // i
        i = i * 2
    return sum

def check_isosceles(x, y, z):
    # Check if all sides are unequal
    condition1 = x != y
    condition2 = y != z
    condition3 = z != x
    
    # Combine conditions to determine if it's not isosceles
    if condition1 and condition2 and condition3:
        return True
    else:
        return False

def check_k_elements(test_list, K):
    res = True
    for tup in test_list:
        for ele in tup:
            if ele != K:
                res = False
                break  # Exit inner loop early if mismatch is found
        if not res:
            break  # Exit outer loop early if mismatch is found
    return res

import math

def count_Divisors(n):
    count = 0
    limit = (int)(math.sqrt(n)) + 2

    for i in range(1, limit):
        if n % i == 0:
            quotient = n // i
            if quotient == i:
                count += 1
            else:
                count += 2

    if count % 2 == 0:
        return "Even"
    else:
        return "Odd"

def first_non_repeating_character(str1):
    ctr = {}
    char_order = []
    
    # Count character occurrences and track order
    for c in str1:
        if c not in ctr:
            char_order.append(c)
            ctr[c] = 1
        else:
            ctr[c] += 1
    
    # Find the first non-repeating character
    for c in char_order:
        if ctr[c] == 1:
            return c
    
    # Return None if no non-repeating character is found
    return None

def split_string_at_lowercase(s):
    """
    Splits the input string at each lowercase letter.

    Parameters:
    s (str): The input string to split.

    Returns:
    list: A list of substrings split at lowercase letters.
    """
    # Initialize an empty list to collect the substrings
    substrings = []
    start_index = 0  # This will track the start of the next substring

    # Iterate through each character in the string
    for index, char in enumerate(s):
        # Check if the character is a lowercase letter
        if char.islower():
            # If it is lowercase, append the substring to the list
            substrings.append(s[start_index:index])
            # Update the start index to the next character after the lowercase letter
            start_index = index + 1

    # Add the last substring after the loop if there's any remaining part
    substrings.append(s[start_index:])

    return substrings

def main():
    # Example usage
    example_string = "HelloWorldThisIsAPythonExample"
    result = split_string_at_lowercase(example_string)
    print(result)  # Output will be: ['HelloW', 'orldThis', 'IsA', 'Python', 'Example']

if __name__ == "__main__":
    main()

def find_first_position(arr: list, target: int) -> int:
    """
    Find the first position of an element in a sorted array using binary search.

    Parameters:
    arr (list): A sorted list of integers.
    target (int): The element to search for.

    Returns:
    int: The index of the first occurrence of the target, or -1 if not found.
    """
    # Edge case: If the array is empty, return -1
    if not arr:
        return -1

    # Initialize pointers for binary search
    left, right = 0, len(arr) - 1
    result = -1  # To store the index of the first occurrence

    while left <= right:
        mid = left + (right - left) // 2  # Calculate mid to avoid overflow

        if arr[mid] == target:
            result = mid  # Update result
            right = mid - 1  # Search left to find the first occurrence
        elif arr[mid] < target:
            left = mid + 1  # Search the right half
        else:
            right = mid - 1  # Search the left half

    return result

# Example usage
if __name__ == "__main__":
    test_cases = [
        ([1, 2, 2, 2, 3, 4], 2),  # Target appears multiple times
        ([1, 3, 5, 7, 9], 5),     # Target appears once
        ([1, 2, 3, 4, 5], 6),     # Target not in array
        ([], 1),                  # Empty array
        ([2, 2, 2, 2], 2),        # All elements are the target
        ([1, 3, 5, 7], 1),        # Target is the first element
        ([1, 3, 5, 7], 7)         # Target is the last element
    ]

    for arr, target in test_cases:
        result = find_first_position(arr, target)
        print(f"Array: {arr}, Target: {target}")
        print(f"First position: {result}")
        print("---")

def find_frequency(arr: list, target: int) -> int:
    """
    Find the frequency of a target number in a given array.

    Parameters:
    arr (list): The input array of integers.
    target (int): The number whose frequency is to be found.

    Returns:
    int: The frequency of the target number in the array.
    """
    # Handle edge case: empty array
    if not arr:
        return 0

    # Use the built-in count() method to find the frequency
    frequency = arr.count(target)

    return frequency

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3, 4, 2, 2, 5], 2),  # Normal case
        ([1, 1, 1, 1], 1),           # All elements are the same
        ([], 5),                     # Empty array
        ([3, 7, 9], 10),             # Target not in array
        ([4, 4, 4, 4, 4], 4),        # All elements are the target
        ([1, 2, 3, 4, 5], 3)         # Single occurrence
    ]

    for arr, target in test_cases:
        result = find_frequency(arr, target)
        print(f"Input Array: {arr}, Target: {target}")
        print(f"Frequency: {result}")
        print("---")


if __name__ == "__main__":
    pass
