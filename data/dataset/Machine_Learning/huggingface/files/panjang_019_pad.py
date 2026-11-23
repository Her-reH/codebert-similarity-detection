import joblib
from sklearn.linear_model import LogisticRegression
import os
from pathlib import Path
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import numpy as np
import matplotlib.pyplot as plt
import sys
from sklearn.neighbors import KNeighborsClassifier


def replace_char(str1, ch, newch):
    # Create a new string with the replaced character
    modified_str = str1.replace(ch, newch)
    # Return the modified string
    return modified_str

import math

def tn_gp(a, n, r):
    exponent = n - 1
    power = math.pow(r, exponent)
    tn = a * power
    return tn

def div_of_nums(nums, m, n):
    # Filter numbers divisible by m or n
    filtered_result = []
    for x in nums:
        if x % m == 0 or x % n == 0:
            filtered_result.append(x)
    return filtered_result

def max_length_list(input_list):
    max_list = max(input_list, key=lambda i: len(i))
    max_length = len(max_list)
    return max_length, max_list

def max_of_three(num1, num2, num3):
    # Initialize the largest number as num3 by default
    lnum = num3
    
    # Check if num1 is the largest
    if (num1 >= num2) and (num1 >= num3):
        lnum = num1
    
    # Check if num2 is the largest
    elif (num2 >= num1) and (num2 >= num3):
        lnum = num2
    
    # Return the largest number
    return lnum

def floor_Min(A, B, N):
    # Determine the maximum value between B-1 and N
    x = max(N, B - 1)
    # Calculate and return the floor of (A * x) / B
    return (A * x) // B

def dog_age(h_age):
    if h_age < 0:
        exit()
    
    if h_age <= 2:
        d_age = h_age * 10.5
    else:
        d_age = 21 + (h_age - 2) * 4
    
    return d_age

import heapq

def larg_nnum(list1, n):
    # Reordered the logic to first prepare the list and then find the largest elements
    if not list1 or n <= 0:
        return []
    
    # Use heapq to find the largest elements
    largest_elements = heapq.nlargest(n, list1)
    
    return largest_elements

def check_greater(arr, number):
    if number > sorted(arr)[-1]:
        return 'Yes, the entered number is greater than those in the array'
    else:
        return 'No, entered number is less than those in the array'

def round_and_sum(list1):
    # Calculate the length of the list
    lenght = len(list1)
    
    # Round each element in the list and multiply by the length
    rounded_list = list(map(round, list1))
    multiplied_list = [x * lenght for x in rounded_list]
    
    # Sum the multiplied list and return the result
    round_and_sum = sum(multiplied_list)
    return round_and_sum

def remove_empty(tuple1):  # Example input: [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')]
    filtered_list = []
    for t in tuple1:
        if t:
            filtered_list.append(t)
    return filtered_list

def check_isosceles(x, y, z):
    # Check if at least two sides are equal
    is_isosceles = False
    if x == y:
        is_isosceles = True
    elif y == z:
        is_isosceles = True
    elif z == x:
        is_isosceles = True
    return is_isosceles

def count_Pairs(arr, n):
    cnt = 0
    for j in range(1, n):
        for i in range(j):
            if arr[i] != arr[j]:
                cnt += 1
    return cnt

def palindrome_lambda(texts):
    # Filter palindromes using a lambda function
    palindromes = filter(lambda x: x == x[::-1], texts)
    # Convert the filter object to a list
    result = list(palindromes)
    return result

def max_product(arr, n):
    # Initialize a list to store maximum product increasing subsequence values
    mpis = [0] * n
    
    # Assign each element of arr to mpis initially
    for i in range(n):
        mpis[i] = arr[i]
    
    # Iterate through the array to update mpis values
    for i in range(1, n):
        # Compare with all previous elements
        for j in range(i):
            # Update mpis[i] if conditions are met
            if arr[i] > arr[j] and mpis[i] < (mpis[j] * arr[i]):
                mpis[i] = mpis[j] * arr[i]
    
    # Return the maximum value in mpis
    return max(mpis)

def word_len(s):
    words = s.split(' ')
    for word in words:
        length = len(word)
        if length % 2 == 0:
            return True
        else:
            return False

import collections as ct

def merge_dictionaries(dict1, dict2):
    # Create a ChainMap with the dictionaries in a different order
    combined = ct.ChainMap(dict2, dict1, {})
    # Convert the ChainMap to a regular dictionary
    result = dict(combined)
    return result

from itertools import groupby

def pack_consecutive_duplicates(list1):
    grouped = groupby(list1)
    result = []
    for key, group in grouped:
        result.append(list(group))
    return result

def get_last_digit(number: int) -> int:
    """
    Returns the last digit of a given integer.

    Parameters:
    number (int): The number from which to extract the last digit.

    Returns:
    int: The last digit of the number.
    """
    # Handle negative numbers by converting them to positive
    number = abs(number)
    
    # Use modulo operation to get the last digit
    last_digit = number % 10
    
    return last_digit

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        12345,      # Positive number
        -6789,      # Negative number
        0,          # Zero
        9,          # Single-digit number
        -1,         # Single-digit negative number
        1000000     # Large number with trailing zeros
    ]

    for test in test_cases:
        result = get_last_digit(test)
        print(f"Input: {test}")
        print(f"Last digit: {result}")
        print("---")

import re

def find_long_words(text: str) -> list:
    """
    Find all words in a string that are at least 4 characters long using regex.

    Parameters:
    text (str): The input string to search for words.

    Returns:
    list: A list of words that are at least 4 characters long.
    """
    # Use regex to find all words with at least 4 characters
    # \b: Word boundary, \w{4,}: Matches 4 or more word characters
    long_words = re.findall(r'\b\w{4,}\b', text)
    
    return long_words

# Example usage
if __name__ == "__main__":
    test_cases = [
        "Hello world! This is a test string.",  # Normal case
        "Short words like a, an, the.",        # Words shorter than 4 characters
        "",                                    # Empty string
        "NoLongWordsHere",                     # Single long word
        "1234 567 89012",                      # Numbers as words
        "Punctuation, is; ignored! right?"     # Punctuation handling
    ]

    for test in test_cases:
        result = find_long_words(test)
        print(f"Input: {test}")
        print(f"Long words: {result}")
        print("---")

def find_pairs_with_sum(arr: list, target_sum: int) -> list:
    """
    Find all unique pairs in the array whose sum equals the target sum.

    Parameters:
    arr (list): A list of integers.
    target_sum (int): The target sum to find pairs for.

    Returns:
    list: A list of tuples, where each tuple represents a pair of numbers whose sum equals the target sum.
    """
    # Edge case: If the array is empty or has less than 2 elements, no pairs can be formed
    if not arr or len(arr) < 2:
        return []

    # Use a set to store seen numbers for O(1) lookup
    seen = set()
    pairs = set()  # Use a set to avoid duplicate pairs

    for num in arr:
        # Calculate the complement (the number needed to reach the target sum)
        complement = target_sum - num

        # If the complement is in the seen set, we found a pair
        if complement in seen:
            # Store the pair in a sorted tuple to avoid duplicates like (3, 5) and (5, 3)
            pair = tuple(sorted((num, complement)))
            pairs.add(pair)

        # Add the current number to the seen set
        seen.add(num)

    # Convert the set of pairs to a list and return it
    return list(pairs)


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 5, 7, -1, 5], 6),  # Normal case
        ([2, 3, 4, 5, 6], 10),  # Multiple pairs
        ([1, 1, 1, 1], 2),      # All elements are the same
        ([], 5),                # Empty array
        ([5], 5),               # Single element
        ([1, 2, 3, 4], 10),     # No pairs
        ([3, 3, 3, 3], 6),      # Duplicate pairs
    ]

    for arr, target_sum in test_cases:
        result = find_pairs_with_sum(arr, target_sum)
        print(f"Input array: {arr}, Target sum: {target_sum}")
        print(f"Pairs found: {result}")
        print("---")


if __name__ == "__main__":
    pass
