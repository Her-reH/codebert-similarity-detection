import joblib
import pandas as pd
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
import sys
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt
from pathlib import Path


from collections import Counter

def combine_dictionaries(dict1, dict2):
    merged_dict = Counter(dict1) + Counter(dict2)
    return merged_dict

def sum_lists(list1, list2):
    combined = map(lambda a, b: a + b, list1, list2)
    return list(combined)

def count_Inversions(array, size):
    inversion_count = 0
    for i in range(size):
        for j in range(i + 1, size):
            if (array[i] > array[j]):
                inversion_count += 1
    return inversion_count

def check_valid_parentheses(input_str):
    stack, bracket_pairs = [], {"(": ")", "{": "}", "[": "]"}
    for bracket in input_str:
        if bracket in bracket_pairs:
            stack.append(bracket)
        elif len(stack) == 0 or bracket_pairs[stack.pop()] != bracket:
            return False
    return len(stack) == 0

import math

def convert_to_radians(angle):
    radians = angle * (math.pi / 180)
    return radians

from heapq import merge

def merge_arrays(arr1, arr2):
    merged_result = list(merge(arr1, arr2))
    return merged_result

def find_negative(numbers):
    for value in numbers:
        if value < 0:
            return value

import math

def calculate_lateral_surface(radius, height):
    slant_height = math.sqrt(radius * radius + height * height)
    lateral_surface_area = math.pi * radius * slant_height
    return lateral_surface_area

def find_maximum(numbers):  
    maximum = numbers[0]  
    for num in numbers:  
        if num > maximum:  
            maximum = num  
    return maximum

def convert_tuple_to_float(input_tuple):
    result = float('.'.join(str(element) for element in input_tuple))
    return result

import sys

def check_sequence(arr, size):
    max_val = -sys.maxsize - 1
    for i in range(1, size):
        if max_val > arr[i]:
            return False
        max_val = max(max_val, arr[i - 1])
    return True

def sum_adjacent_elements(numbers):
    output = [y + x for x, y in zip(numbers[:-1], numbers[1:])]
    return output

def locate_last_instance(arr, target):
    (start, end) = (0, len(arr) - 1)
    last_index = -1
    while start <= end:
        middle = (start + end) // 2
        if target == arr[middle]:
            last_index = middle
            start = middle + 1
        elif target < arr[middle]:
            end = middle - 1
        else:
            start = middle + 1
    return last_index

def compare_tuples(tuple1, tuple2):
    result = all(a < b for a, b in zip(tuple1, tuple2))
    return result

def calculate_min_operations(array, size, divisor):
    maximum_value = max(array)
    result = 0
    for index in range(0, size):
        if ((maximum_value - array[index]) % divisor != 0):
            return -1
        else:
            result += (maximum_value - array[index]) / divisor
    return int(result)

def shift_first_element(input_list):
    input_list = input_list[-1:] + input_list[:-1]
    return input_list

def calculate_square_of_length(items):
    return (len(items))**2

def calculate_carol_number(power):
    carol_num = (2 ** power) - 1
    return carol_num * carol_num - 2

def count_positive_numbers(numbers):
    positive_count = 0
    for value in numbers:
        if value >= 0:
            positive_count += 1
    return positive_count


if __name__ == "__main__":
    pass
