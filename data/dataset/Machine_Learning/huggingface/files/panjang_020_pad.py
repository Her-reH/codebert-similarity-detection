import sys
import math
from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
import random
import os
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
import json
from pathlib import Path


def convert_tuple_to_number(digits):
    number = 0
    for digit in digits:
        number = number * 10 + digit
    return number

def is_triangleexists(a, b, c):
    if a == 0 or b == 0 or c == 0 or (a + b + c) != 180:
        return False
    else:
        if (a + b) < c and (b + c) < a and (a + c) < b:
            return False
        else:
            return True

import re

def check_text_case(input_text):
    pattern = '^[A-Z][a-z]+$'
    if re.match(pattern, input_text):
        return 'Match found!'
    else:
        return 'No match!'

def column_sum(matrix, col_index):
    total = 0
    for row in matrix:
        total += row[col_index]
    return total

def find_first_missing_positive(nums, size):
    # Check if 1 is present in the array
    has_one = False
    for num in nums:
        if num == 1:
            has_one = True
            break
    if not has_one:
        return 1
    
    # Replace non-positive numbers and numbers larger than size with 1
    for i in range(size):
        if nums[i] <= 0 or nums[i] > size:
            nums[i] = 1
    
    # Use the array indices to mark the presence of numbers
    for i in range(size):
        index = (nums[i] - 1) % size
        nums[index] += size
    
    # Find the first index that hasn't been marked
    for i in range(size):
        if nums[i] <= size:
            return i + 1
    
    return size + 1

def calculate_product_average(values):
    product = 1
    count = 0
    while count < len(values):
        product *= values[count]
        count += 1
    return product / len(values)

def count_even_numbers(nums):
    even_count = 0
    for num in nums:
        if num % 2 == 0:
            even_count += 1
    return even_count

def is_month_with_30_days(month_num):
    months_with_30 = [4, 6, 9, 11]
    return month_num in months_with_30

def find_Min(arr, low, high):
    while low < high:
        mid = low + (high - low) // 2
        if arr[mid] > arr[high]:
            low = mid + 1
        elif arr[mid] < arr[high]:
            high = mid
        else:
            high -= 1
    return arr[high]

def tuple_int_str(tuple_str):
    result = []
    for x in tuple_str:
        result.append((int(x[0]), int(x[1])))
    return tuple(result)

def largest_prime_factor(n: int) -> int:
    """
    Find the largest prime factor of a given number.

    Parameters:
    n (int): The number to find the largest prime factor for.

    Returns:
    int: The largest prime factor of the number.
    """
    # Handle edge cases: numbers less than 2
    if n < 2:
        raise ValueError("Input must be an integer greater than or equal to 2.")

    # Start with the smallest prime factor
    factor = 2

    # Divide n by factor until it's no longer divisible
    while factor * factor <= n:
        if n % factor == 0:
            n //= factor  # Divide n by factor
        else:
            factor += 1  # Move to the next potential factor

    # If n is still greater than 1, it is the largest prime factor
    return n

# Example usage
if __name__ == "__main__":
    test_cases = [
        13195,  # Normal case
        17,     # Prime number itself
        2,      # Smallest prime
        1,      # Edge case (invalid)
        600851475143  # Large number
    ]

    for num in test_cases:
        try:
            result = largest_prime_factor(num)
            print(f"Input: {num}")
            print(f"Largest prime factor: {result}")
        except ValueError as e:
            print(f"Input: {num}")
            print(f"Error: {e}")
        print("---")

def find_k_pairs(arr1, arr2, k):
    """
    Find k pairs consisting of one element from arr1 and one element from arr2.
    
    Parameters:
    arr1 (list): The first array from which to select elements.
    arr2 (list): The second array from which to select elements.
    k (int): The number of pairs to find.
    
    Returns:
    list: A list of k pairs (tuples) from the input arrays.
    """
    # Initialize an empty list to store the resulting pairs
    pairs = []
    
    # Using nested loops to generate pairs
    for i in range(len(arr1)):
        for j in range(len(arr2)):
            # Append the pair (arr1[i], arr2[j]) to the pairs list
            pairs.append((arr1[i], arr2[j]))
            # If we have found k pairs, return the result
            if len(pairs) == k:
                return pairs

    # If fewer than k pairs exist, return what we have
    return pairs

def main():
    # Example arrays
    arr1 = [1, 2, 3]
    arr2 = ['a', 'b', 'c']
    
    # Specify the number of pairs required
    k = 5
    
    # Find and print the k pairs
    result = find_k_pairs(arr1, arr2, k)
    print("Found pairs:", result)

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
