from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from pathlib import Path
from sklearn.neighbors import KNeighborsClassifier
import pandas as pd
import numpy as np
import sys
import joblib
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression


from collections import Counter

def combine_dicts(dict1, dict2):
    combined = Counter()
    for key, value in dict1.items():
        combined[key] += value
    for key, value in dict2.items():
        combined[key] += value
    return combined

def sum_lists(list1, list2):
    """
    Adds corresponding elements of two lists.
    :param list1: First list of numbers
    :param list2: Second list of numbers
    :return: A list containing the sum of corresponding elements
    """
    summed = []
    for i in range(len(list1)):
        summed.append(list1[i] + list2[i])
    return summed

def count_inversions(array, size):
    """
    Count the number of inversions in an array.
    :param array: The input array
    :param size: The size of the array
    :return: The number of inversions
    """
    inversions = 0
    i = 0
    while i < size:
        j = i + 1
        while j < size:
            if array[i] > array[j]:
                inversions += 1
            j += 1
        i += 1
    return inversions

def check_valid_parentheses(s):
    stack = []
    pairs = {")": "(", "}": "{", "]": "["}
    for char in s:
        if char in pairs.values():
            stack.append(char)
        elif char in pairs.keys():
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack

import math

def convert_to_radians(angle):
    """
    Convert a given angle from degrees to radians.
    :param angle: The angle in degrees
    :return: The angle in radians
    """
    return math.radians(angle)

def combine_lists(num1, num2):
    combined = []
    i, j = 0, 0
    # Merge the two lists manually
    while i < len(num1) and j < len(num2):
        if num1[i] < num2[j]:
            combined.append(num1[i])
            i += 1
        else:
            combined.append(num2[j])
            j += 1
    # Append any remaining elements from num1 or num2
    while i < len(num1):
        combined.append(num1[i])
        i += 1
    while j < len(num2):
        combined.append(num2[j])
        j += 1
    return combined

def find_negative_number(numbers):
    for i in range(len(numbers)):
        if numbers[i] < 0:
            return numbers[i]

import math

def cone_lateral_area(radius, height):
    slant_height = math.hypot(radius, height)
    lateral_area = math.pi * radius * slant_height
    return lateral_area

def find_max_value(numbers):
    max_val = numbers[0]
    i = 1
    while i < len(numbers):
        if numbers[i] > max_val:
            max_val = numbers[i]
        i += 1
    return max_val

def convert_tuple_to_float(input_tuple):
    result = 0.0
    for index, element in enumerate(input_tuple):
        result += float(element) * (10 ** (-index))
    return result

import sys

def check_sequence(arr, length):
    current_max = -sys.maxsize - 1
    for i in range(1, length):
        if current_max > arr[i]:
            return False
        current_max = max(current_max, arr[i - 1])
    return True

def add_consecutive_nums(nums):
    result = []
    for i in range(len(nums) - 1):
        result.append(nums[i] + nums[i + 1])
    return result


if __name__ == "__main__":
    pass
