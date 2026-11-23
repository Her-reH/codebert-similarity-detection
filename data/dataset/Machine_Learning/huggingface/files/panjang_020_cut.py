import sys
from pathlib import Path
import json
import math
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
import os
import random
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import numpy as np
from sklearn.preprocessing import StandardScaler


def tuple_to_int(nums):
    # Convert the tuple of numbers into a single integer
    result = int(''.join(map(str, nums)))
    # Return the final integer result
    return result

def is_triangleexists(a, b, c):
    # Check if all angles are non-zero and their sum equals 180 degrees
    if a != 0 and b != 0 and c != 0 and (a + b + c) == 180:
        # Verify the triangle inequality theorem for angles
        if (a + b) >= c or (b + c) >= a or (a + c) >= b:
            # If conditions are met, a valid triangle exists
            return True
        else:
            # If not, no valid triangle exists
            return False
    else:
        # If angles are invalid, no triangle exists
        return False

import re

def text_uppercase_lowercase(text):
    # Define a regex pattern to match strings starting with uppercase letters followed by lowercase letters
    patterns = '[A-Z]+[a-z]+$'
    # Check if the input text matches the pattern
    if re.search(patterns, text):
        # Return a success message if a match is found
        return 'Found a match!'
    else:
        # Return a failure message if no match is found
        return 'Not matched!'

def sum_column(list1, C):
    # Calculate the total of values in the specified column C across all rows in list1
    result = sum(row[C] for row in list1)
    # Return the computed sum
    return result

def first_Missing_Positive(arr, n):
    # Initialize a pointer to track the presence of 1
    ptr = 0
    # Check if 1 exists in the array
    for i in range(n):
        if arr[i] == 1:
            ptr = 1
            break
    # If 1 is not found, return 1 as the smallest missing positive
    if ptr == 0:
        return 1
    # Replace non-positive numbers and numbers greater than n with 1
    for i in range(n):
        if arr[i] <= 0 or arr[i] > n:
            arr[i] = 1
    # Use the array indices to mark the presence of numbers
    for i in range(n):
        arr[(arr[i] - 1) % n] += n
    # Find the first index where the value is less than or equal to n
    for i in range(n):
        if arr[i] <= n:
            return i + 1
    # If all numbers from 1 to n are present, return n + 1
    return n + 1

def multiply_num(numbers):
    # Initialize the product to 1
    total = 1
    # Iterate through each number in the list
    for x in numbers:
        # Multiply the current number with the total
        total *= x
    # Return the average of the product
    return total / len(numbers)

def count_even(array_nums):
    # Calculate the number of even integers in the given list
    count_even = len(list(filter(lambda x: (x % 2 == 0), array_nums)))
    # Return the count of even numbers
    return count_even


if __name__ == "__main__":
    pass
