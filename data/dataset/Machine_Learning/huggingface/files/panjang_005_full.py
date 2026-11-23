import json
import numpy as np
from sklearn.pipeline import Pipeline
import sys
import pandas as pd
from pathlib import Path
from collections import Counter
import os


import math  

def even_binomial_Coeff_Sum(n):  
    # This function calculates the sum of even binomial coefficients for a given n.  
    # It uses bitwise shift to compute the result efficiently.  
    return (1 << (n - 1))

def check_subset_list(list1, list2):
    # Initialize variables with the first elements of the lists
    l1, l2 = list1[0], list2[0]
    # Assume all elements in list2 exist in list1
    exist = True
    # Iterate through each element in list2
    for i in list2:
        # If an element is not found in list1, set exist to False
        if i not in list1:
            exist = False
    # Return the result of the subset check
    return exist

def binary_search(item_list, item):
    # Initialize the starting and ending indices of the list
    first = 0
    last = len(item_list) - 1
    # Flag to track if the item is found
    found = False
    # Loop until the search range is valid and the item is not found
    while first <= last and not found:
        # Calculate the middle index of the current search range
        mid = (first + last) // 2
        # Check if the middle element matches the target item
        if item_list[mid] == item:
            found = True
        else:
            # Adjust the search range based on the comparison
            if item < item_list[mid]:
                last = mid - 1
            else:
                first = mid + 1
    # Return whether the item was found
    return found

import re

def extract_max(input):
    # Extract all numeric sequences from the input string
    numbers = re.findall('\d+', input)
    # Convert the extracted strings to integers
    numbers = map(int, numbers)
    # Return the largest number found
    return max(numbers)

def find_first_occurrence(A, x):
    # Initialize search boundaries
    (left, right) = (0, len(A) - 1)
    # Default result if x is not found
    result = -1
    # Perform binary search
    while left <= right:
        # Calculate the middle index
        mid = (left + right) // 2
        # Check if x is found at mid
        if x == A[mid]:
            result = mid
            # Adjust the right boundary to search for earlier occurrences
            right = mid - 1
        # If x is smaller, search the left half
        elif x < A[mid]:
            right = mid - 1
        # If x is larger, search the right half
        else:
            left = mid + 1
    # Return the index of the first occurrence or -1 if not found
    return result

def is_undulating(n):
    # Check if the number has fewer than 3 digits
    if (len(n) <= 2):
        return False
    # Iterate through the number to verify the undulating pattern
    for i in range(2, len(n)):
        # If the pattern breaks, return False
        if (n[i - 2] != n[i]):
            return False
    # If the pattern holds, return True
    return True

def listify_list(list1):
    # Convert each element in the input list into a list
    result = list(map(list, list1))
    # Return the transformed list
    return result

def cube_nums(nums):
    # This function computes the cube of each number in the input list
    # nums: list of numbers to be cubed
    # Returns: list of cubed numbers
    cube_nums = list(map(lambda x: x ** 3, nums))
    return cube_nums

def merge(lst):
    # Combines elements from sublists into new lists using zip
    return [list(ele) for ele in list(zip(*lst))]

def count_charac(str1):
    # Initialize a counter to zero
    total = 0
    # Iterate through each character in the string
    for i in str1:
        # Increment the counter by 1 for each character
        total = total + 1
    # Return the total count of characters
    return total

def remove_tuples(test_list, K):
    # Filter out tuples from the list whose length is not equal to K
    res = [ele for ele in test_list if len(ele) != K]
    # Return the filtered list
    return res

def sum_even_odd(list1):
    # Find the first even number in the list, or return -1 if none exists
    first_even = next((el for el in list1 if el % 2 == 0), -1)
    # Find the first odd number in the list, or return -1 if none exists
    first_odd = next((el for el in list1 if el % 2 != 0), -1)
    # Return the sum of the first even and first odd numbers
    return (first_even + first_odd)

def solution(a, b, n):
    # Initialize a counter to track possible values of x
    i = 0
    # Iterate while the product of i and a is less than or equal to n
    while i * a <= n:
        # Check if the remaining value (n - i*a) is divisible by b
        if (n - (i * a)) % b == 0:
            # If divisible, return the values of x and y
            return ("x = ", i, ", y = ", int((n - (i * a)) / b))
        # Increment the counter to check the next possible value of x
        i = i + 1
    # If no solution is found, return "No solution"
    return ("No solution")


if __name__ == "__main__":
    pass
