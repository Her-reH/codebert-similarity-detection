from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt
import numpy as np
from sklearn.pipeline import Pipeline
import pandas as pd
from sklearn.linear_model import LogisticRegression
from pathlib import Path
from sklearn.model_selection import train_test_split
import math


def count_Digit(n):
    count = 0
    while n != 0:
        count += 1
        n //= 10
    return count

def remove_list_range(list1, leftrange, rightrange):
    filtered_list = []
    for i in list1:
        if min(i) >= leftrange and max(i) <= rightrange:
            filtered_list.append(i)
    return filtered_list

def find_fixed_point(arr, n):
    # Iterate through the array
    for index in range(n):
        # Check if the current element matches its index
        if index == arr[index]:
            return index
    # Return -1 if no fixed point is found
    return -1

def series_sum(number):
    # Calculate the sum of squares using the formula
    numerator = number * (number + 1) * (2 * number + 1)
    total = numerator / 6
    return total

def even_num(x):
    # Check if the number is even by evaluating the remainder
    is_even = x % 2 == 0
    # Return the result of the check
    return is_even

def concatenate_strings(test_tup1, test_tup2):
    # Create a list to store concatenated elements
    concatenated_list = []
    
    # Iterate through the tuples and concatenate corresponding elements
    for ele1, ele2 in zip(test_tup1, test_tup2):
        concatenated_list.append(ele1 + ele2)
    
    # Convert the list back to a tuple
    res = tuple(concatenated_list)
    
    return res

def Find_Max_Length(lst):
    lengths = [len(x) for x in lst]
    maxLength = max(lengths)
    return maxLength

def check_Odd_Parity(x):
    parity = 0
    if x != 0:
        while x:
            parity += 1
            x = x & (x - 1)
    return parity % 2 == 1

def dict_depth(d):
    if not isinstance(d, dict):
        return 0
    
    if not d:
        return 1
    
    depths = []
    for value in d.values():
        depths.append(dict_depth(value))
    
    return 1 + max(depths)

def char_frequency(str1):
    dict = {}
    for n in str1:
        if n in dict:
            dict[n] += 1
        else:
            dict[n] = 1
    return dict

def check_none(test_tup):
    # Use map to check for None elements
    mapped_result = map(lambda ele: ele is None, test_tup)
    # Check if any element is None
    res = any(mapped_result)
    return res

def is_Two_Alter(s):
    # Check if the first two characters are the same
    if s[0] == s[1]:
        return False
    
    # Iterate through the string to check alternating pattern
    for i in range(len(s) - 2):
        if s[i] != s[i + 2]:
            return False
    
    # If all checks pass, return True
    return True

class Node:
    def __init__(self, data):
        self.right = None
        self.left = None
        self.data = data

def max_height(node):
    if node is None:
        return 0
    
    right_height = max_height(node.right)
    left_height = max_height(node.left)
    
    if right_height > left_height:
        return right_height + 1
    else:
        return left_height + 1


if __name__ == "__main__":
    pass
