import math
import sys
import os
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import json


import re

def find_string_pattern(input_text):
        regex_pattern = '^\w+'
        if re.search(regex_pattern, input_text):
                return 'Match found!'
        else:
                return 'No match!'

def calculate_pairwise_xor_sum(numbers, size):
    total = 0
    for first_index in range(0, size):
        for second_index in range(first_index + 1, size):
            total = total + (numbers[first_index] ^ numbers[second_index])
    return total

def check_break_even(cost_price, selling_price):
    if selling_price == cost_price:
        return True
    else:
        return False

def max_subset_size(arr, size):
    memo = [0 for _ in range(size)]
    memo[size - 1] = 1
    for i in range(size - 2, -1, -1):
        maximum = 0
        for j in range(i + 1, size):
            if arr[j] % arr[i] == 0 or arr[i] % arr[j] == 0:
                maximum = max(maximum, memo[j])
        memo[i] = 1 + maximum
    return max(memo)

def create_matrix(rows, cols):
    matrix = [[0 for column in range(cols)] for row in range(rows)]
    for row in range(rows):
        for column in range(cols):
            matrix[row][column] = row * column
    return matrix

def duplicate_tuples(input_tuple, count):
    result = ((input_tuple,) * count)
    return result

def check_bits_in_range(number, start, end):
    mask = ((1 << end) - 1) ^ ((1 << (start - 1)) - 1)
    result = number & mask
    if (mask == result):
        return True
    return False


if __name__ == "__main__":
    pass
