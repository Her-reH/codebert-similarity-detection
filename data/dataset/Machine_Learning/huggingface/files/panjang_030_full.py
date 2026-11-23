import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
import os
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier


def count_bidirectional(test_list):
    res = 0
    list_length = len(test_list)
    
    for idx in range(list_length):
        for iidx in range(idx + 1, list_length):
            first_pair = test_list[idx]
            second_pair = test_list[iidx]
            
            if first_pair[1] == second_pair[0] and first_pair[0] == second_pair[1]:
                res += 1
                
    return str(res)

import re

def end_num(input_string):
    # Define the regex pattern to check if the string ends with a digit
    pattern = re.compile(r".*\d$")
    
    # Use the pattern to match the input string
    match_result = pattern.match(input_string)
    
    # Return True if a match is found, otherwise False
    if match_result:
        return True
    return False

def find_platform(arr, dep, n):
    # Sort arrival and departure times
    dep.sort()
    arr.sort()
    
    # Initialize variables
    result = 1
    plat_needed = 1
    j = 0
    i = 1
    
    # Iterate through arrival and departure times
    while (j < n and i < n):
        if (arr[i] <= dep[j]):
            plat_needed += 1
            i += 1
        else:
            plat_needed -= 1
            j += 1
        
        # Update the result if needed
        if (plat_needed > result):
            result = plat_needed
    
    return result

def multiply_int(x, y):
    if y == 1:
        return x
    elif y == 0:
        return 0
    elif y < 0:
        return -multiply_int(x, -y)
    else:
        return x + multiply_int(x, y - 1)

import math

def set_Right_most_Unset_Bit(n):
    if n == 0:
        return 1
    if (n & (n + 1)) == 0:
        return n
    pos = int(math.log2(~n & -~n) + 1)
    return (1 << (pos - 1)) | n

def get_Pos_Of_Right_most_Set_Bit(n):
    return int(math.log2(n & -n) + 1)

def concatenate_elements(list):
    ans = ' '
    result = ans
    for i in list:
        result = result + ' ' + i
    return result

def permutation_coefficient(n, k):
    # Initialize the DP table with zeros
    P = [[0 for _ in range(k + 1)] for _ in range(n + 1)]
    
    # Fill the DP table
    for i in range(n + 1):
        for j in range(min(i, k) + 1):
            if j == 0:
                P[i][j] = 1
            else:
                P[i][j] = P[i - 1][j] + (j * P[i - 1][j - 1])
            # Reset the next column if j < k
            if j < k:
                P[i][j + 1] = 0
    
    # Return the result
    return P[n][k]

def check_subset(list1, list2):
    # Check if all elements in list2 are present in list1
    is_subset = True
    for item in list2:
        if item not in list1:
            is_subset = False
            break
    return is_subset

def find_Points(l1, r1, l2, r2):
    # Determine the minimum of l1 and l2, or return -1 if they are equal
    x = -1 if l1 == l2 else min(l1, l2)
    # Determine the maximum of r1 and r2, or return -1 if they are equal
    y = -1 if r1 == r2 else max(r1, r2)
    return (x, y)

def test_distinct(data):
    unique_elements = set(data)
    if len(data) == len(unique_elements):
        return True
    else:
        return False

import re

def change_date_format(dt):
    # Define the regex pattern for matching the date format
    pattern = r'(\d{4})-(\d{1,2})-(\d{1,2})'
    # Use the sub function to rearrange the date components
    formatted_date = re.sub(pattern, '\\3-\\2-\\1', dt)
    # Return the formatted date
    return formatted_date

def check_Even_Parity(x):
    parity = 0
    while x != 0:
        parity += 1
        x = x & (x - 1)
    return parity % 2 == 0


if __name__ == "__main__":
    pass
