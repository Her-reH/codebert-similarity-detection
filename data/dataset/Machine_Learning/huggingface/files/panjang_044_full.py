import numpy as np
import json
from sklearn.preprocessing import StandardScaler
import os
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys
from sklearn.ensemble import RandomForestClassifier


def answer(L, R):
    # Check if the condition is met
    condition = (2 * L <= R)
    
    # Return the appropriate result based on the condition
    if condition:
        return (L, 2 * L)
    else:
        return -1

def sort_sublists(input_list):
    # Create a new list to store sorted sublists
    sorted_list = []
    
    # Iterate through each sublist in the input list
    for sublist in input_list:
        # Sort the sublist based on the first element of each tuple
        sorted_sublist = sorted(sublist, key=lambda x: x[0])
        # Append the sorted sublist to the result list
        sorted_list.append(sorted_sublist)
    
    # Return the final list of sorted sublists
    return sorted_list

def count_element_freq(test_tuple):
    res = {}
    flattened = flatten(test_tuple)
    
    for ele in flattened:
        if ele not in res:
            res[ele] = 0
        res[ele] += 1
    
    return res

def flatten(test_tuple):
    for tup in test_tuple:
        if isinstance(tup, tuple):
            yield from flatten(tup)
        else:
            yield tup

def max_sum_increasing_subseq(a, n, index, k):
    dp = [[0] * n for _ in range(n)]
    
    for i in range(1, n):
        for j in range(n):
            dp[i][j] = dp[i - 1][j]  # Default to previous value
            if a[j] > a[i] and j > i:
                dp[i][j] = max(dp[i - 1][i] + a[j], dp[i][j])  # Update if condition met

    for i in range(n):
        if a[i] > a[0]:
            dp[0][i] = a[i] + a[0]
        else:
            dp[0][i] = a[i]

    return dp[index][k]

import re

def split_list(text):
    # Reordered logic: first define the pattern, then apply it
    pattern = '[A-Z][^A-Z]*'
    matches = re.findall(pattern, text)
    return matches

def re_arrange_array(arr, n):
    j = 0
    for i in range(n):
        if arr[i] < 0:
            # Swap elements
            arr[i], arr[j] = arr[j], arr[i]
            j += 1
    return arr

def are_Rotations(string1, string2):
    # Check if the lengths of the two strings are equal
    if len(string1) != len(string2):
        return False
    
    # Concatenate the first string with itself
    concatenated = string1 + string1
    
    # Check if the second string is a substring of the concatenated string
    if string2 in concatenated:
        return True
    else:
        return False


if __name__ == "__main__":
    pass
