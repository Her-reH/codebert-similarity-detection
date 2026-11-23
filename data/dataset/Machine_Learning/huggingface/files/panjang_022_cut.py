import matplotlib.pyplot as plt
import joblib
import math
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from collections import Counter
import sys
import json
import os
from sklearn.linear_model import LogisticRegression
import random


def check_min_heap(arr, i):
    # Check if the right child index is out of bounds
    if 2 * i + 2 > len(arr):
        return True
    
    # Evaluate the left child condition
    left_child = (arr[i] <= arr[2 * i + 1]) and check_min_heap(arr, 2 * i + 1)
    
    # Evaluate the right child condition
    right_child = (2 * i + 2 == len(arr)) or (arr[i] <= arr[2 * i + 2] 
                                      and check_min_heap(arr, 2 * i + 2))
    
    # Return the combined result of left and right child checks
    return left_child and right_child

def recur_gcd(a, b):
    if a == 0 or b == 0:
        return max(a, b)
    
    smaller = min(a, b)
    larger = max(a, b)
    
    if smaller == 1:
        return 1
    
    remainder = larger % smaller
    return recur_gcd(smaller, remainder)

def even_bit_toggle_number(n):
    count = 0
    res = 0
    temp = n
    
    while temp > 0:
        if count % 2 == 1:
            res |= (1 << count)
        temp >>= 1
        count += 1
    
    return n ^ res

def Find_Max(lst):
    # Calculate the maximum value in the list
    max_value = max(x for x in lst)
    # Return the maximum value
    return max_value

def surfacearea_cube(l):
    # Calculate the surface area of a cube
    area = l * l
    total_surfacearea = 6 * area
    return total_surfacearea

def sorted_models(models):
    # Define the sorting key
    key_function = lambda x: x['color']
    # Perform the sorting operation
    sorted_list = sorted(models, key=key_function)
    # Return the sorted list
    return sorted_list

import re

def check_email(email):
    regex_pattern = '^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'
    
    if re.search(regex_pattern, email):
        return "Valid Email"
    else:
        return "Invalid Email"

def inversion_elements(test_tup):
    # Convert tuple to list for mapping
    temp_list = list(test_tup)
    # Apply bitwise NOT operation to each element
    inverted_list = map(lambda x: ~x, temp_list)
    # Convert the result back to a tuple
    res = tuple(inverted_list)
    return res

def even_position(nums):
    # Check if all elements at even indices are even and at odd indices are odd
    for i in range(len(nums)):
        if nums[i] % 2 != i % 2:
            return False
    return True

def add_dict_to_tuple(test_tup, test_dict):
    # Convert tuple to list for modification
    temp_list = list(test_tup)
    # Append the dictionary to the list
    temp_list.append(test_dict)
    # Convert the list back to a tuple
    modified_tuple = tuple(temp_list)
    # Return the modified tuple
    return modified_tuple

def intersection_array(array_nums1, array_nums2):
    # Filter elements in array_nums2 that are also in array_nums1
    filtered_elements = filter(lambda x: x in array_nums1, array_nums2)
    # Convert the filtered result to a list
    result = list(filtered_elements)
    return result


if __name__ == "__main__":
    pass
