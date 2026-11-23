from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import math
import sys
from collections import Counter
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import numpy as np
import pandas as pd


def check_string(str1):
    # Define the validation rules as lambda functions
    rules = [
        lambda s: any(char.isupper() for char in s) or 'String must have 1 upper case character.',
        lambda s: any(char.islower() for char in s) or 'String must have 1 lower case character.',
        lambda s: any(char.isdigit() for char in s) or 'String must have 1 number.',
        lambda s: len(s) >= 7 or 'String length should be at least 8.'
    ]

    # Apply the rules and collect error messages
    errors = []
    for rule in rules:
        validation_result = rule(str1)
        if validation_result != True:
            errors.append(validation_result)

    # If no errors, add a success message
    if not errors:
        errors.append('Valid string.')

    return errors

def min_val(listval):
    filtered_values = [i for i in listval if isinstance(i, int)]
    return min(filtered_values)

def sum_list(lst1, lst2):
    # Initialize an empty list to store the result
    res_list = []
    
    # Iterate through the indices of the lists
    for i in range(len(lst1)):
        # Add corresponding elements and append to the result list
        res_list.append(lst1[i] + lst2[i])
    
    # Return the final result list
    return res_list

def is_Isomorphic(str1, str2):
    # Create dictionaries to store character indices
    dict_str1 = {}
    dict_str2 = {}

    # Populate dict_str1 with indices of characters in str1
    for index, char in enumerate(str1):
        dict_str1[char] = dict_str1.get(char, []) + [index]

    # Populate dict_str2 with indices of characters in str2
    for index, char in enumerate(str2):
        dict_str2[char] = dict_str2.get(char, []) + [index]

    # Compare sorted values of both dictionaries
    return sorted(dict_str1.values()) == sorted(dict_str2.values())

def dealnnoy_num(n, m):
    # Base case: if either n or m is 0, return 1
    if n == 0 or m == 0:
        return 1
    
    # Recursive case: reorder the recursive calls
    result = dealnnoy_num(m, n - 1)
    result += dealnnoy_num(m - 1, n)
    result += dealnnoy_num(m - 1, n - 1)
    
    return result

import heapq as hq

def heap_queue_largest(nums, n):
    # Reordered implementation
    result = hq.nlargest(n, nums)
    return result

def count_Set_Bits(n):
    n += 1
    powerOf2 = 2
    cnt = n // 2
    while powerOf2 <= n:
        totalPairs = n // powerOf2
        cnt += (totalPairs // 2) * powerOf2
        if totalPairs & 1:
            cnt += n % powerOf2
        powerOf2 <<= 1
    return cnt


if __name__ == "__main__":
    pass
