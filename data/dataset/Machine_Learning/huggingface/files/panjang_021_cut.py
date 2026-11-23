from sklearn.pipeline import Pipeline
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import math
from sklearn.linear_model import LogisticRegression
from pathlib import Path
from collections import Counter
from sklearn.preprocessing import StandardScaler
import random


def find_equal_tuple(Input, k):
    # Initialize a flag to check tuple lengths
    flag = 1
    # Iterate through each tuple in the input list
    for tuple in Input:
        # If the length of the tuple is not equal to k, set flag to 0
        if len(tuple) != k:
            flag = 0
            break
    # Return the flag value
    return flag

def get_equal(Input, k):
    # Check if all tuples have the same length using find_equal_tuple
    if find_equal_tuple(Input, k) == 1:
        # Return message if all tuples have the same length
        return ("All tuples have same length")
    else:
        # Return message if tuples do not have the same length
        return ("All tuples do not have same length")

def cummulative_sum(test_list):
    # Calculate the total sum of all elements in the nested list
    res = sum(map(sum, test_list))
    # Return the computed result
    return (res)

def extract_unique(test_dict):
    # Gather all unique elements from the dictionary values and sort them
    unique_elements = list(sorted({element for value in test_dict.values() for element in value}))
    # Return the sorted list of unique elements
    return unique_elements

def count_reverse_pairs(test_list):
    # Calculate the number of reverse pairs in the list
    # A reverse pair occurs when an element matches the reverse of another element
    res = sum([1 for idx in range(0, len(test_list)) for idxn in range(idx, len(
        test_list)) if test_list[idxn] == str(''.join(list(reversed(test_list[idx]))))])
    # Return the total count of reverse pairs as a string
    return str(res)

def sort_mixed_list(mixed_list):
    # Extract and sort all integer elements from the list
    int_part = sorted([i for i in mixed_list if type(i) is int])
    # Extract and sort all string elements from the list
    str_part = sorted([i for i in mixed_list if type(i) is str])
    # Combine the sorted integers and strings, with integers first
    return int_part + str_part

import math

def round_up(a, digits):
    # Calculate the smallest unit based on the number of digits
    n = 10**-digits
    # Round up the number to the nearest multiple of the smallest unit
    return round(math.ceil(a / n) * n, digits)

def check(arr, n):
    # Initialize a flag to track the sequence
    g = 0
    # Iterate through the array starting from the second element
    for i in range(1, n):
        # Check if the sequence is increasing after a decrease
        if (arr[i] - arr[i - 1] > 0 and g == 1):
            return False
        # Mark if a decrease is detected
        if (arr[i] - arr[i - 1] < 0):
            g = 1
    # Return True if the sequence is valid
    return True

def swap_List(newList):
    # Determine the length of the list
    size = len(newList)
    # Store the first element temporarily
    temp = newList[0]
    # Replace the first element with the last element
    newList[0] = newList[size - 1]
    # Place the stored first element in the last position
    newList[size - 1] = temp
    # Return the modified list
    return newList

def overlapping(list1, list2):
    # Initialize counters for list lengths
    c = 0
    d = 0
    
    # Calculate the length of the first list
    for i in list1:
        c += 1
    
    # Calculate the length of the second list
    for i in list2:
        d += 1
    
    # Check for overlapping elements
    for i in range(0, c):
        for j in range(0, d):
            if list1[i] == list2[j]:
                # Return 1 if overlapping element is found
                return 1
    
    # Return 0 if no overlapping elements are found
    return 0

def parabola_focus(a, b, c):
    # Calculate the focus of a parabola given coefficients a, b, and c
    # The focus is a tuple representing the (x, y) coordinates
    focus = ((-b / (2 * a)), ((4 * a * c - b * b + 1) / (4 * a)))
    # Return the calculated focus
    return focus


if __name__ == "__main__":
    pass
