import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
import numpy as np
import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from pathlib import Path
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
import sys


from collections import Counter

def add_dict(d1, d2):
    combined = Counter(d2) + Counter(d1)
    return combined

def add_list(nums1, nums2):
    # Combine the lists using a lambda function
    combined = map(lambda x, y: x + y, nums1, nums2)
    # Convert the result to a list and return
    return list(combined)

def get_Inv_Count(arr, n):
    inv_count = 0
    for j in range(1, n):
        for i in range(j):
            if arr[i] > arr[j]:
                inv_count += 1
    return inv_count

def is_valid_parenthese(str1):
    pchar = {"(": ")", "{": "}", "[": "]"}
    stack = []
    
    for parenthese in str1:
        if parenthese in pchar:
            stack.append(parenthese)
        else:
            if len(stack) == 0:
                return False
            if pchar[stack.pop()] != parenthese:
                return False
    
    return len(stack) == 0

import math

def radian_degree(angle):
    # Convert the angle from degrees to radians
    conversion_factor = math.pi / 180
    radian_value = angle * conversion_factor
    return radian_value

from heapq import merge

def combine_lists(num1, num2):
    merged_result = list(merge(num1, num2))
    return merged_result

def neg_nos(list1):
    # Initialize a variable to store the result
    result = None
    
    # Iterate through the list
    for num in list1:
        # Check if the number is negative
        if num < 0:
            # Assign the negative number to result
            result = num
            # Exit the loop immediately
            break
    
    # Return the first negative number found
    return result

import math

def lateralsurface_cone(r, h):
    # Calculate the slant height first
    slant_height = math.sqrt(r * r + h * h)
    
    # Compute the lateral surface area
    lateral_surface_area = math.pi * r * slant_height
    
    # Return the result
    return lateral_surface_area

def find_max_positive(numbers):  
    maximum_value = numbers[0]  
    
    for number in numbers:  
        if number > maximum_value:  
            maximum_value = number  
    
    return maximum_value

def tuple_to_float(test_tup):
    # Convert each element in the tuple to a string
    str_elements = [str(ele) for ele in test_tup]
    # Join the string elements with a dot separator
    combined_str = '.'.join(str_elements)
    # Convert the combined string to a float
    res = float(combined_str)
    return res

import sys

def solve(a, n):
    mx = -sys.maxsize - 1
    for j in range(1, n):
        mx = max(mx, a[j - 1])
        if mx > a[j]:
            return False
    return True

def add_consecutive_nums(nums):
    # Create a list to store the results
    result = []
    
    # Iterate through the list and add consecutive numbers
    for i in range(len(nums) - 1):
        sum_pair = nums[i] + nums[i + 1]
        result.append(sum_pair)
    
    # Return the final result
    return result

def find_last_occurrence(A, x):
    result = -1
    (left, right) = (0, len(A) - 1)
    
    while left <= right:
        mid = (left + right) // 2
        
        if x < A[mid]:
            right = mid - 1
        elif x > A[mid]:
            left = mid + 1
        else:
            result = mid
            left = mid + 1
    
    return result

def check_greater(test_tup1, test_tup2):
    comparison_results = [x < y for x, y in zip(test_tup1, test_tup2)]
    res = all(comparison_results)
    return res

def min_Ops(arr, n, k):
    res = 0
    max1 = max(arr)
    
    for i in range(n):
        difference = max1 - arr[i]
        if difference % k != 0:
            return -1
        res += difference // k
    
    return res

def move_first(test_list):
    # Extract the last element and the rest of the list
    last_element = test_list[-1:]
    remaining_elements = test_list[:-1]
    
    # Combine the last element with the remaining elements
    new_list = last_element + remaining_elements
    
    return new_list

def count_list(input_list):
    list_length = len(input_list)
    squared_length = list_length * list_length
    return squared_length

def get_carol(n):
    power = 2 ** n
    carol_number = power - 1
    final_result = carol_number * carol_number - 2
    return final_result

def pos_count(list):
    # Initialize the counter
    pos_count = 0
    
    # Iterate through the list
    for num in list:
        # Check if the number is positive
        if num >= 0:
            # Increment the counter
            pos_count += 1
    
    # Return the count of positive numbers
    return pos_count

def find_min_difference(tuples):
    """
    This function finds the minimum difference between pairs of numbers
    in the given tuples.

    :param tuples: A list of tuples containing numerical values.
    :return: The minimum difference between any two numbers in the tuples
             or None if the input is invalid.
    """
    # Check if the input is empty or contains no tuples
    if not tuples or not all(isinstance(t, tuple) for t in tuples):
        return None

    # Step 1: Flatten the tuples into a single list
    flat_list = [num for t in tuples for num in t]

    # Step 2: Sort the flat list to find minimum differences efficiently
    flat_list.sort()

    # Step 3: Initialize minimum difference to a large value
    min_diff = float('inf')

    # Step 4: Calculate the differences between consecutive sorted elements
    for i in range(1, len(flat_list)):
        diff = flat_list[i] - flat_list[i - 1]
        if diff < min_diff:
            min_diff = diff

    # Step 5: Return the minimum difference found
    return min_diff if min_diff != float('inf') else None


def main():
    # Example input: list of tuples
    tuples = [(10, 15), (20, 30), (5, 7), (8, 12), (25, 28)]
    min_difference = find_min_difference(tuples)
    
    if min_difference is not None:
        print(f"The minimum difference between the tuple pairs is: {min_difference}")
    else:
        print("Invalid input or no pairs found.")


if __name__ == "__main__":
    main()

def nth_octagonal_number(n):
    """
    Calculate the nth octagonal number using the formula:
    O(n) = n * (3n - 2)

    Parameters:
    n (int): The term of the octagonal number to calculate. Must be a positive integer.

    Returns:
    int: The nth octagonal number.
    """
    # Validate the input
    if n <= 0:
        raise ValueError("Input must be a positive integer.")

    # Calculate the nth octagonal number using the formula
    octagonal_number = n * (3 * n - 2)

    return octagonal_number


def main():
    # Example usage of the nth_octagonal_number function
    try:
        n = 5  # Change this value to compute different octagonal numbers
        result = nth_octagonal_number(n)
        print(f"The {n}th octagonal number is: {result}")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
