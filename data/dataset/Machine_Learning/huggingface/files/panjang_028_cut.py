from sklearn.preprocessing import StandardScaler
import os
from collections import Counter
import pandas as pd
import random
import matplotlib.pyplot as plt
import math
import json
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


import re

def check_literals(text, patterns):
    index = 0
    while index < len(patterns):
        if re.search(patterns[index], text):
            return 'Matched!'
        index += 1
    return 'Not Matched!'

def find_smallest_missing(arr, start, end):
    while start <= end:
        mid = start + (end - start) // 2
        if arr[mid] == mid:
            start = mid + 1
        else:
            end = mid - 1
    return start

def diff_even_odd(list1):
    even_found = False
    odd_found = False
    first_even = -1
    first_odd = -1
    
    for el in list1:
        if not even_found and el % 2 == 0:
            first_even = el
            even_found = True
        if not odd_found and el % 2 != 0:
            first_odd = el
            odd_found = True
        if even_found and odd_found:
            break
    
    return first_even - first_odd

def subtract_tuples(tuple1, tuple2):
    result = tuple(i - j for i, j in zip(tuple1, tuple2))
    return result

import re

def convert_case(input_str):
    # Replace uppercase letters with underscores and lowercase letters
    step1 = re.sub('([a-z0-9])([A-Z])', r'\1_\2', input_str)
    # Replace uppercase letters followed by lowercase letters with underscores
    step2 = re.sub('([A-Z])([a-z])', r'_\1\2', step1)
    # Convert the final string to lowercase
    return step2.lower()

def get_element(array, ranges, rotations, index):
    for rotation in reversed(range(rotations)):
        start, end = ranges[rotation]
        if start <= index <= end:
            if index == start:
                index = end
            else:
                index -= 1
    return array[index]

def re_order(A):
    k = 0
    while k < len(A):
        if A[k]:
            A[k] = A[k]
            k += 1
        else:
            break
    for i in range(k, len(A)):
        A[i] = 0
    return A

def find_balance_index(array):
    """
    Find the equilibrium index of an array.
    :param array: The input array of integers
    :return: The index where the sum of left and right elements are equal, or -1 if no such index exists
    """
    right_sum = sum(array)
    left_sum = 0
    for index, value in enumerate(array):
        right_sum -= value
        if left_sum == right_sum:
            return index
        left_sum += value
    return -1

import cmath

def convert_polar_rect(a, b):
    # Create a complex number from the given real and imaginary parts
    complex_num = complex(a, b)
    
    # Convert the complex number to polar form
    polar_form = cmath.polar(complex_num)
    
    # Generate a rectangular form with magnitude 2 and phase pi
    rect_form = cmath.rect(2, cmath.pi)
    
    # Return both forms as a tuple
    return polar_form, rect_form

def get_first_and_last_elements(tuple_data):
    first_element = tuple_data[0]
    last_element = tuple_data[len(tuple_data) - 1]
    return (first_element, last_element)


if __name__ == "__main__":
    pass
