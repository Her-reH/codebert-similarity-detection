from collections import Counter
import os
import sys
import numpy as np
from sklearn.linear_model import LogisticRegression
from pathlib import Path
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


import re

def strip_extra_spaces(text):
    return re.sub(r'\s+', ' ', text)

from operator import itemgetter

def sort_by_inner_index(list_data, index_no):
    result = list_data[:]  # Create a copy of the list
    result.sort(key=lambda x: x[index_no])  # Use lambda instead of itemgetter
    return result

def find_max_even_length(s):
    n = len(s)
    current_length = 0
    max_length = 0
    start_index = -1

    for i in range(n):
        if s[i] == ' ':
            if current_length % 2 == 0:
                if max_length < current_length:
                    max_length = current_length
                    start_index = i - current_length
            current_length = 0
        else:
            current_length += 1

    if current_length % 2 == 0:
        if max_length < current_length:
            max_length = current_length
            start_index = n - current_length

    if start_index == -1:
        return "-1"
    return s[start_index: start_index + max_length]

def calculate_triangle_perimeter(side1, side2, side3):
    """
    Calculate the perimeter of a triangle.
    :param side1: Length of the first side
    :param side2: Length of the second side
    :param side3: Length of the third side
    :return: The perimeter of the triangle
    """
    total = 0
    total += side1
    total += side2
    total += side3
    return total

def abbreviate_street(address):
    if address.endswith('Road'):
        return address[:-4] + 'Rd.'
    return address

from array import array

def count_negatives(numbers):
    total = len(numbers)
    negative_total = sum(1 for num in numbers if num < 0)
    return round(negative_total / total, 2)

def max_sum_of_three_consecutive(arr, n):
    if n == 0:
        return 0
    sum = [0] * n
    sum[0] = arr[0]
    if n > 1:
        sum[1] = arr[0] + arr[1]
    if n > 2:
        sum[2] = max(arr[1] + arr[2], arr[0] + arr[2], sum[1])
    i = 3
    while i < n:
        sum[i] = max(sum[i-1], sum[i-2] + arr[i], arr[i] + arr[i-1] + sum[i-3])
        i += 1
    return sum[-1]


if __name__ == "__main__":
    pass
