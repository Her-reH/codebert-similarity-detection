import joblib
from collections import Counter
import sys
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import numpy as np
import json
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import random


def find_Min_Diff(arr, n):
    # Sort the array to find the minimum difference between adjacent elements
    arr = sorted(arr)
    # Initialize the difference with a very large value
    diff = 10**20
    # Iterate through the array to find the smallest difference
    for i in range(n - 1):
        # Update the difference if a smaller one is found
        if arr[i + 1] - arr[i] < diff:
            diff = arr[i + 1] - arr[i]
    # Return the smallest difference found
    return diff

from math import tan, pi

def perimeter_polygon(s, l):
    # Calculate the perimeter of a regular polygon
    # s: number of sides, l: length of each side
    perimeter = s * l
    # Return the computed perimeter
    return perimeter

def extract_missing(test_list, strt_val, stop_val):
    # Initialize an empty list to store the missing ranges
    res = []
    # Iterate through each sublist in the test_list
    for sub in test_list:
        # Check if the start value is less than the current sublist's start
        if sub[0] > strt_val:
            # Append the missing range to the result list
            res.append((strt_val, sub[0]))
            # Update the start value to the current sublist's end
            strt_val = sub[1]
        # Check if the start value is still less than the stop value
        if strt_val < stop_val:
            # Append the remaining range to the result list
            res.append((strt_val, stop_val))
    # Return the list of missing ranges
    return res

def even_Power_Sum(n):
    # Initialize the sum variable to store the result
    sum = 0; 
    # Iterate through the range from 1 to n (inclusive)
    for i in range(1, n + 1): 
        # Calculate the even number (2 * i)
        j = 2 * i; 
        # Add the fourth power of the even number to the sum
        sum = sum + (j * j * j * j); 
    # Return the final computed sum
    return sum;

def number_ctr(str):
    # Initialize a counter to track the number of digits
    number_ctr = 0
    # Iterate through each character in the string
    for i in range(len(str)):
        # Check if the character is a digit
        if str[i] >= '0' and str[i] <= '9':
            # Increment the counter if it's a digit
            number_ctr += 1
    # Return the total count of digits
    return number_ctr

import math  

def next_Perfect_Square(N):  
    # Find the integer part of the square root of N and increment by 1  
    nextN = math.floor(math.sqrt(N)) + 1  
    # Return the square of the incremented value to get the next perfect square  
    return nextN * nextN

def maximum_segments(n, a, b, c):
    # Initialize a dynamic programming array with -1
    dp = [-1] * (n + 10)
    # Base case: 0 segments can be formed with length 0
    dp[0] = 0
    # Iterate through all possible lengths up to n
    for i in range(0, n):
        # If the current length is reachable
        if dp[i] != -1:
            # Check if adding segment 'a' is within bounds
            if i + a <= n:
                dp[i + a] = max(dp[i] + 1, dp[i + a])
            # Check if adding segment 'b' is within bounds
            if i + b <= n:
                dp[i + b] = max(dp[i] + 1, dp[i + b])
            # Check if adding segment 'c' is within bounds
            if i + c <= n:
                dp[i + c] = max(dp[i] + 1, dp[i + c])
    # Return the maximum segments for length n
    return dp[n]

def diff_consecutivenums(nums):
    # This function computes the difference between consecutive elements in a list.
    # nums: input list of numbers
    # Returns: list of differences between consecutive elements
    result = [b - a for a, b in zip(nums[:-1], nums[1:])]
    return result

def max_length(list1):
    # Determine the length of the longest sublist in the given list
    max_length = max(len(x) for x in list1)
    # Find the sublist with the maximum length
    max_list = max((x) for x in list1)
    # Return both the maximum length and the corresponding sublist
    return (max_length, max_list)

from operator import eq

def count_same_pair(nums1, nums2):
    # Calculate the number of matching pairs between nums1 and nums2
    result = sum(map(eq, nums1, nums2))
    # Return the total count of identical pairs
    return result


if __name__ == "__main__":
    pass
