import json
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
import sys
from pathlib import Path
import joblib
from sklearn.pipeline import Pipeline
import random
from collections import Counter
import numpy as np


import sys

def find_closet(A, B, C, p, q, r):
    diff = sys.maxsize
    res_i, res_j, res_k = 0, 0, 0
    i, j, k = 0, 0, 0

    while i < p and j < q and k < r:
        minimum = min(A[i], B[j], C[k])
        maximum = max(A[i], B[j], C[k])

        if maximum - minimum < diff:
            diff = maximum - minimum
            res_i, res_j, res_k = i, j, k

        if diff == 0:
            break

        if A[i] == minimum:
            i += 1
        elif B[j] == minimum:
            j += 1
        else:
            k += 1

    return A[res_i], B[res_j], C[res_k]

def get_inv_count(arr, n):
    inv_count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if arr[j] < arr[i]:
                inv_count = inv_count + 1
    return inv_count

import math

def first_Digit(n):
    fact = 1
    for i in range(2, n + 1):
        fact *= i
        # Remove trailing zeros
        while fact % 10 == 0:
            fact //= 10
    # Extract the first digit
    while fact >= 10:
        fact //= 10
    return math.floor(fact)

def first_even(nums):
    # Use a generator expression to find the first even number
    even_check = (el for el in nums if el % 2 == 0)
    # Return the first even number or -1 if none exists
    return next(even_check, -1)

def get_max_sum(n):
    res = list()
    res.append(1)
    res.append(0)

    i = 2
    
    while i < n + 1:
        half_value = res[int(i / 2)]
        third_value = res[int(i / 3)]
        fourth_value = res[int(i / 4)]
        fifth_value = res[int(i / 5)]
        total_value = half_value + third_value + fourth_value + fifth_value
        res.append(max(i, total_value))
        i += 1  # Increment i

    return res[n]

def filter_oddnumbers(nums):
    # First, create a lambda function to check for odd numbers
    is_odd = lambda x: x % 2 != 0
    # Then, apply the filter function using the lambda
    odd_nums = list(filter(is_odd, nums))
    # Finally, return the filtered list
    return odd_nums

def Check_Solution(a, b, c):
    result = "No"
    if a == c:
        result = "Yes"
    return result

def highest_Power_of_2(n):
    # Initialize result variable
    res = 0
    
    # Iterate from n downwards
    for i in range(n, 0, -1):
        # Check if i is a power of 2
        if (i & (i - 1)) == 0:
            # Assign the result and break the loop
            res = i
            break
    
    # Return the result
    return res

def zip_tuples(test_tup1, test_tup2):
    # Initialize an empty list to store the result
    res = []
    
    # Iterate through the first tuple with index
    for idx, val in enumerate(test_tup1):
        # Calculate the index for the second tuple using modulo
        second_idx = idx % len(test_tup2)
        # Append the tuple pair to the result list
        res.append((val, test_tup2[second_idx]))
    
    # Return the final result
    return res

def gcd(p, q):
    while q != 0:
        remainder = p % q
        p = q
        q = remainder
    return p

def is_coprime(x, y):
    return gcd(x, y) == 1

def find_longest_conseq_subseq(arr, n):
    # Initialize variables
    ans = 0
    count = 0
    
    # Sort the array and remove duplicates
    unique_elements = []
    arr.sort()
    unique_elements.append(arr[0])
    
    for i in range(1, n):
        if arr[i] != arr[i - 1]:
            unique_elements.append(arr[i])
    
    # Calculate the longest consecutive subsequence
    for i in range(len(unique_elements)):
        if i > 0 and unique_elements[i] == unique_elements[i - 1] + 1:
            count += 1
        else:
            count = 1
        ans = max(ans, count)
    
    return ans

def max_product_subarray(nums: list[int]) -> int:
    """
    Find the maximum product of a contiguous subarray in the given array.

    Parameters:
    nums (list[int]): A list of integers.

    Returns:
    int: The maximum product of a contiguous subarray.
    """
    # Edge case: If the array is empty, return 0 or handle as needed
    if not nums:
        return 0

    # Initialize variables to track the maximum and minimum product so far
    max_product = nums[0]  # Stores the maximum product found so far
    min_product = nums[0]  # Stores the minimum product found so far (to handle negative numbers)
    result = nums[0]       # Stores the final result

    # Iterate through the array starting from the second element
    for i in range(1, len(nums)):
        # If the current number is negative, swap max_product and min_product
        # because multiplying by a negative number can turn the min into max and vice versa
        if nums[i] < 0:
            max_product, min_product = min_product, max_product

        # Update max_product and min_product for the current position
        max_product = max(nums[i], max_product * nums[i])  # Either start a new subarray or continue the current one
        min_product = min(nums[i], min_product * nums[i])  # Same logic for min_product

        # Update the result with the maximum product found so far
        result = max(result, max_product)

    return result


# Test cases
if __name__ == "__main__":
    # Example test cases
    test_cases = [
        [2, 3, -2, 4],  # Expected: 6 (subarray [2, 3])
        [-2, 0, -1],    # Expected: 0 (subarray [0])
        [-2, 3, -4],    # Expected: 24 (subarray [3, -4])
        [0, 2],         # Expected: 2 (subarray [2])
        [-1, -2, -3],   # Expected: 6 (subarray [-1, -2, -3])
        [],             # Expected: 0 (empty array)
        [1],            # Expected: 1 (single element)
    ]

    for test in test_cases:
        print(f"Input: {test}")
        print(f"Maximum product subarray: {max_product_subarray(test)}")
        print("---")

def min_removals_to_constrain_diff(arr: list[int], k: int) -> int:
    """
    Find the minimum number of elements to remove such that the difference between
    the maximum and minimum values in the remaining array is <= k.

    Parameters:
    arr (list[int]): The input array of integers.
    k (int): The maximum allowed difference between max and min.

    Returns:
    int: The minimum number of elements to remove.
    """
    # Handle edge cases
    if not arr or len(arr) <= 1:
        return 0

    # Sort the array to make it easier to find min and max in any subarray
    arr.sort()

    # Initialize variables
    n = len(arr)
    min_removals = n  # Start with the worst-case scenario (remove all elements)
    left = 0  # Left pointer of the sliding window

    # Use a sliding window to find the longest subarray where max - min <= k
    for right in range(n):
        # While the current window violates the condition, move the left pointer
        while arr[right] - arr[left] > k:
            left += 1
        # Update the minimum number of removals
        min_removals = min(min_removals, n - (right - left + 1))

    return min_removals

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 3, 4, 9, 10, 11, 12, 17, 20], 4),  # Expected: 3
        ([1, 5, 6, 7, 8, 9], 2),               # Expected: 3
        ([1, 2, 3, 4, 5], 0),                  # Expected: 4
        ([], 5),                               # Expected: 0
        ([10], 5),                             # Expected: 0
        ([1, 1, 1, 1, 1], 0),                  # Expected: 0
    ]

    for arr, k in test_cases:
        result = min_removals_to_constrain_diff(arr, k)
        print(f"Input: arr = {arr}, k = {k}")
        print(f"Minimum removals: {result}")
        print("---")


if __name__ == "__main__":
    pass
