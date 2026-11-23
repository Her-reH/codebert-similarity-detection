import random
import sys
import matplotlib.pyplot as plt
import math
import json
from sklearn.linear_model import LogisticRegression
from collections import Counter
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import os
import joblib


def check_min_heap(arr, i):
    # Check if the current node is a leaf node
    if 2 * i + 2 > len(arr):
        return True
    # Verify the left child and recursively check its subtree
    left_child = (arr[i] <= arr[2 * i + 1]) and check_min_heap(arr, 2 * i + 1)
    # Verify the right child and recursively check its subtree if it exists
    right_child = (2 * i + 2 == len(arr)) or (arr[i] <= arr[2 * i + 2] 
                                      and check_min_heap(arr, 2 * i + 2))
    # Ensure both left and right subtrees satisfy the min-heap property
    return left_child and right_child

def recur_gcd(a, b):
    # Determine the smaller and larger of the two numbers
    low = min(a, b)
    high = max(a, b)
    
    # If the smaller number is 0, the GCD is the larger number
    if low == 0:
        return high
    # If the smaller number is 1, the GCD is 1
    elif low == 1:
        return 1
    # Otherwise, recursively compute the GCD
    else:
        return recur_gcd(low, high % low)

def even_bit_toggle_number(n):
    # Initialize variables for result, counter, and a temporary copy of n
    res = 0; count = 0; temp = n
    # Iterate through the bits of the number
    while (temp > 0):
        # Toggle bits at even positions
        if (count % 2 == 1):
            res = res | (1 << count)
        # Increment the counter and shift the temporary number
        count = count + 1
        temp >>= 1
    # Return the result of XOR operation with the original number
    return n ^ res

def Find_Max(lst):
    # Determine the maximum value in the input list
    maxList = max((x) for x in lst)
    # Return the identified maximum value
    return maxList

def surfacearea_cube(l):
    # Compute the total surface area of a cube
    surfacearea = 6 * l * l
    # Return the calculated surface area
    return surfacearea

def sorted_models(models):
    # Sort the list of models based on the 'color' attribute
    sorted_models = sorted(models, key=lambda model: model['color'])
    # Return the sorted list
    return sorted_models

import re

# Regular expression pattern to validate email addresses
regex = '^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'

# Function to verify if an email is valid
def check_email(email):
    # Check if the email matches the regex pattern
    if(re.search(regex, email)):
        return "Valid Email"  # Return this if the email is valid
    else:
        return "Invalid Email"  # Return this if the email is invalid

def inversion_elements(test_tup):
    # Compute the bitwise NOT of each element in the tuple
    res = tuple(list(map(lambda x: ~x, list(test_tup))))
    # Return the resulting tuple
    return res

def even_position(nums):
    # This function checks if elements at even indices are even and elements at odd indices are odd.
    # nums: list of integers
    # Returns: True if the condition is satisfied, otherwise False
    return all(nums[i] % 2 == i % 2 for i in range(len(nums)))

def add_dict_to_tuple(test_tup, test_dict):
    # Convert the tuple to a list for modification
    test_tup = list(test_tup)
    # Append the dictionary to the list
    test_tup.append(test_dict)
    # Convert the list back to a tuple
    test_tup = tuple(test_tup)
    # Return the updated tuple
    return test_tup

def intersection_array(array_nums1, array_nums2):
    # Find common elements between the two arrays
    result = list(filter(lambda x: x in array_nums1, array_nums2))
    # Return the list of intersecting elements
    return result

def set_Bit_Number(n):
    # Check if the input number is zero
    if (n == 0):
        return 0
    # Initialize the most significant bit (msb) to zero
    msb = 0
    # Reduce the number by half
    n = int(n / 2)
    # Continue halving the number until it becomes zero
    while (n > 0):
        n = int(n / 2)
        # Increment the msb count
        msb += 1
    # Return the value of 2 raised to the power of msb
    return (1 << msb)

def array_3d(m, n, o):
    # Create a 3D array with dimensions m x n x o
    # Each element is initialized with '*'
    array_3d = [[['*' for col in range(m)] for col in range(n)] for row in range(o)]
    # Return the generated 3D array
    return array_3d

def check_Type_Of_Triangle(a, b, c):
    # Calculate the squares of the sides
    sqa = pow(a, 2)
    sqb = pow(b, 2)
    sqc = pow(c, 2)
    
    # Check if the triangle is right-angled
    if (sqa == sqa + sqb or sqb == sqa + sqc or sqc == sqa + sqb):
        return "Right-angled Triangle"
    # Check if the triangle is obtuse-angled
    elif (sqa > sqc + sqb or sqb > sqa + sqc or sqc > sqa + sqb):
        return "Obtuse-angled Triangle"
    # If neither, it must be acute-angled
    else:
        return "Acute-angled Triangle"

def capitalize_first_last_letters(str1):
    # Convert the input string to title case
    str1 = result = str1.title()
    # Initialize an empty string for the result
    result = ""
    # Iterate through each word in the string
    for word in str1.split():
        # Capitalize the first and last letters of each word
        result += word[:-1] + word[-1].upper() + " "
    # Return the final result, removing the trailing space
    return result[:-1]

def find_max(test_list):
    # Determine the highest integer value in the nested list
    res = max(int(j) for i in test_list for j in i)
    # Return the maximum value found
    return (res)


if __name__ == "__main__":
    pass
