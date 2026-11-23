from sklearn.pipeline import Pipeline
import json
from sklearn.model_selection import train_test_split
import pandas as pd
from collections import Counter
from sklearn.ensemble import RandomForestClassifier
import joblib
from sklearn.preprocessing import StandardScaler
import sys
import numpy as np
import random


def find_Min_Diff(arr,n): 
    arr = sorted(arr) 
    diff = 10**20 
    for i in range(n-1): 
        if arr[i+1] - arr[i] < diff: 
            diff = arr[i+1] - arr[i]  
    return diff

from math import tan, pi

def perimeter_polygon(s, l):
    perimeter = s * l
    return perimeter

def extract_missing(test_list, strt_val, stop_val):
    res = []
    for sub in test_list:
        if sub[0] > strt_val:
            res.append((strt_val, sub[0]))
            strt_val = sub[1]
        if strt_val < stop_val:
            res.append((strt_val, stop_val))
    return res

def even_Power_Sum(n): 
    sum = 0; 
    for i in range(1,n + 1): 
        j = 2*i; 
        sum = sum + (j*j*j*j); 
    return sum;

def number_ctr(str):
    number_ctr = 0
    for i in range(len(str)):
        if str[i] >= '0' and str[i] <= '9': number_ctr += 1
    return number_ctr

import math

def next_Perfect_Square(N): 
    nextN = math.floor(math.sqrt(N)) + 1
    return nextN * nextN

def maximum_segments(n, a, b, c) : 
	dp = [-1] * (n + 10) 
	dp[0] = 0
	for i in range(0, n) : 
		if (dp[i] != -1) : 
			if(i + a <= n ): 
				dp[i + a] = max(dp[i] + 1, 
							dp[i + a]) 
			if(i + b <= n ): 
				dp[i + b] = max(dp[i] + 1, 
							dp[i + b]) 
			if(i + c <= n ): 
				dp[i + c] = max(dp[i] + 1, 
							dp[i + c]) 
	return dp[n]

def diff_consecutivenums(nums):
    result = [b-a for a, b in zip(nums[:-1], nums[1:])]
    return result

def max_length(list1):
    max_length = max(len(x) for x in list1)
    max_list = max((x) for x in list1)
    return (max_length, max_list)

from operator import eq

def count_same_pair(nums1, nums2):
    result = sum(map(eq, nums1, nums2))
    return result

def move_zeroes_to_end(arr: list) -> list:
    """
    Move all zeroes to the end of the list while maintaining the relative order of non-zero elements.

    Parameters:
    arr (list): A list of integers.

    Returns:
    list: A list with all zeroes moved to the end.
    """
    # Edge case: If the list is empty or has only one element, return it as is
    if not arr or len(arr) == 1:
        return arr

    # Initialize a pointer to track the position for the next non-zero element
    non_zero_ptr = 0

    # Iterate through the list and move non-zero elements to the front
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[non_zero_ptr] = arr[i]  # Place the non-zero element at the current pointer
            non_zero_ptr += 1           # Move the pointer forward

    # Fill the remaining positions with zeroes
    for i in range(non_zero_ptr, len(arr)):
        arr[i] = 0

    return arr


# Test cases to verify the solution
if __name__ == "__main__":
    test_cases = [
        [0, 1, 0, 3, 12],  # Normal case
        [0, 0, 0, 1],      # Multiple zeroes at the beginning
        [1, 2, 3, 4],      # No zeroes
        [0, 0, 0],         # All zeroes
        [],                # Empty list
        [1, 0, 2, 0, 3],   # Zeroes interspersed
        [0]                # Single element (zero)
    ]

    for test in test_cases:
        result = move_zeroes_to_end(test)
        print(f"Input: {test}")
        print(f"Output: {result}")
        print("---")

def nth_rectangular_number(n):
    """
    Calculate the n-th rectangular number.
    
    A rectangular number is defined as the product of two consecutive integers: n and n + 1.
    
    Parameters:
    n (int): The position of the rectangular number to find (1-based index).
    
    Returns:
    int: The n-th rectangular number, or None if n is less than 1.
    """
    # Check for valid input
    if n < 1:
        return None  # Return None for invalid input (0 or negative numbers)
    
    # Calculate the n-th rectangular number using the formula R(n) = n * (n + 1)
    rectangular_number = n * (n + 1)
    
    return rectangular_number

def main():
    # Example usage:
    # Get the n-th rectangular number for user input
    n = int(input("Enter the position (n) of the rectangular number you want to find: "))
    result = nth_rectangular_number(n)
    
    if result is not None:
        print(f"The {n}-th rectangular number is: {result}")
    else:
        print("Please enter a positive integer greater than 0.")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
