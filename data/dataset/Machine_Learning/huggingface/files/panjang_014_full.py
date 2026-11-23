from sklearn.pipeline import Pipeline
import sys
from sklearn.ensemble import RandomForestClassifier
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os
from sklearn.linear_model import LogisticRegression
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import random


def find_maximum(listval):
    maximum = None
    for item in listval:
        if isinstance(item, int):
            if maximum is None or item > maximum:
                maximum = item
    return maximum

def verify_value(dict, n):
    for value in dict.values():
        if value != n:
            return False
    return True

def get_key(dictionary, index):
    keys = list(dictionary.keys())
    return keys[index]

def check_power_of_two_sum(num):
    """
    Check if a number can be expressed as the sum of powers of two.
    :param num: The number to check
    :return: True if the number is even, False otherwise
    """
    return num % 2 == 0

def find_kth_element(arr, n, k):
    swapped = True
    while swapped:
        swapped = False
        for j in range(n - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        n -= 1
    return arr[k - 1]

def combine_dictionaries(dict1, dict2):
    result = {}
    for key, value in dict1.items():
        result[key] = value
    for key, value in dict2.items():
        result[key] = value
    return result

def strip_spaces(input_string):
    result = ""
    for char in input_string:
        if char != ' ':
            result += char
    return result

def calculate_circumference(radius):
    """
    Calculate the circumference of a circle.
    :param radius: The radius of the circle
    :return: The circumference of the circle
    """
    pi = 3.1415
    circumference = pi * (radius * 2)
    return circumference

def remove_even_chars(s):
    result = ''
    i = 0
    while i < len(s):
        if (i + 1) % 2 != 0:
            result += s[i]
        i += 1
    return result

def list_to_number(lst):
    """
    Convert a list of integers into a single integer.
    :param lst: The list of integers to convert
    :return: The resulting integer
    """
    res = 0
    for i in lst:
        res = res * 10 + i
    return res

def calculate_triangles(N, K):
    if N < K:
        return -1
    else:
        upper_triangles = ((N - K + 1) * (N - K + 2)) // 2
        lower_triangles = ((N - 2 * K + 1) * (N - 2 * K + 2)) // 2
        return upper_triangles + lower_triangles

def count_filtered_names(names):
    filtered_names = []
    for name in names:
        if name[0].isupper() and name[1:].islower():
            filtered_names.append(name)
    total_length = sum(len(name) for name in filtered_names)
    return total_length

import re

def check_pattern(input_text):
    regex = '^[A-Z][a-z]+$'
    if re.match(regex, input_text):
        return 'Yes'
    else:
        return 'No'

def find_odd_occurrence(array, size):
    """
    Find the element that occurs an odd number of times in the array.
    :param array: The input array
    :param size: The size of the array
    :return: The element with an odd occurrence, or -1 if not found
    """
    occurrence_map = {}
    for num in array:
        if num in occurrence_map:
            occurrence_map[num] += 1
        else:
            occurrence_map[num] = 1
    
    for key, value in occurrence_map.items():
        if value % 2 != 0:
            return key
    return -1

def shell_sort(arr):
    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap = gap // 2
    return arr

def max_path_sum(triangle, rows, cols):
    i = rows - 1
    while i >= 0:
        j = 0
        while j <= i:
            if triangle[i + 1][j] > triangle[i + 1][j + 1]:
                triangle[i][j] += triangle[i + 1][j]
            else:
                triangle[i][j] += triangle[i + 1][j + 1]
            j += 1
        i -= 1
    return triangle[0][0]


if __name__ == "__main__":
    pass
