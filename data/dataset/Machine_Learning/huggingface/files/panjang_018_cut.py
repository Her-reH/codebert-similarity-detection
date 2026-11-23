from sklearn.model_selection import train_test_split
import random
import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from collections import Counter
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import json
import sys


def calculate_inverse_divisor(N, Sum):
    result = Sum / N
    return round(result, 2)

def interleave_lists(list1, list2, list3):
    result = []
    for i in range(len(list1)):
        result.append(list1[i])
        result.append(list2[i])
        result.append(list3[i])
    return result

def find_first_element(arr, n, k):
    frequency = {}
    for element in arr:
        if element in frequency:
            frequency[element] += 1
        else:
            frequency[element] = 1
    
    for element in arr:
        if frequency[element] == k:
            return element
    
    return -1

def find_last_occurrence(arr, x, n):
    left = 0
    right = n - 1
    result = -1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == x:
            result = mid
            left = mid + 1
        elif arr[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return result

def calculate_perimeter(diameter, height):
    """
    Calculate the perimeter of a rectangle.
    :param diameter: The width of the rectangle
    :param height: The height of the rectangle
    :return: The perimeter of the rectangle
    """
    perimeter = (diameter + height) * 2
    return perimeter

def min_Swaps(str1, str2):
    count_zero = 0
    count_one = 0
    
    for i in range(len(str1)):
        if str1[i] != str2[i]:
            if str1[i] == '0':
                count_zero += 1
            else:
                count_one += 1
    
    swaps = (count_zero // 2) + (count_one // 2)
    
    if count_zero % 2 == 0 and count_one % 2 == 0:
        return swaps
    elif (count_zero + count_one) % 2 == 0:
        return swaps + 2
    else:
        return -1

def replace_blank(input_str, replacement_char):
    result = ""
    for ch in input_str:
        if ch == ' ':
            result += replacement_char
        else:
            result += ch
    return result

import re

def check_number_start_with_five(input_string):
    pattern = re.compile(r"^5")
    return bool(pattern.search(input_string))


if __name__ == "__main__":
    pass
