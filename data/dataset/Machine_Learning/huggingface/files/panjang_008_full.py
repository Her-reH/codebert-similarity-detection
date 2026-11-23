import os
import pandas as pd
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
import math
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
from pathlib import Path
import sys


def calculate_Difference(array, size):
    array.sort()
    current_count = 0
    max_frequency = 0
    min_frequency = size

    i = 0
    while i < size - 1:
        if array[i] == array[i + 1]:
            current_count += 1
            i += 1
        else:
            max_frequency = max(max_frequency, current_count)
            min_frequency = min(min_frequency, current_count)
            current_count = 0
            i += 1

    return max_frequency - min_frequency

def multiply_tuple(nums):
    product = 1
    i = 0
    while i < len(nums):
        product *= nums[i]
        i += 1
    return product

def calculate_median(base1, base2, height):
    return (base1 + base2) / 2

def verify_tuple(tuplex, tuple1):
    return tuple1 in tuplex

import re

def find_zero_one_pattern(input_text):
    pattern = 'ab?'
    if re.search(pattern, input_text):
        return 'Match found!'
    else:
        return 'No match!'

def find_max_sum_with_constraint(nums, size, limit):
    nums.sort()
    memo = [0] * size
    memo[0] = 0
    for idx in range(1, size):
        memo[idx] = memo[idx - 1]
        if nums[idx] - nums[idx - 1] < limit:
            if idx >= 2:
                memo[idx] = max(memo[idx], memo[idx - 2] + nums[idx] + nums[idx - 1])
            else:
                memo[idx] = max(memo[idx], nums[idx] + nums[idx - 1])
    return memo[size - 1]

class Pair:
    def __init__(self, a, b):
        self.a = a
        self.b = b

def max_chain_length(arr, n):
    max_length = 0
    mcl = [1] * n

    for i in range(1, n):
        for j in range(i):
            if arr[i].a > arr[j].b and mcl[i] <= mcl[j]:
                mcl[i] = mcl[j] + 1

    for i in range(n):
        if mcl[i] > max_length:
            max_length = mcl[i]

    return max_length

import cmath

def calculate_phase(real, imag):
    """
    Calculate the phase angle of a complex number.
    :param real: The real part of the complex number
    :param imag: The imaginary part of the complex number
    :return: The phase angle in radians
    """
    # Create the complex number
    z = complex(real, imag)
    
    # Calculate the phase angle using arctangent
    if z.real == 0:
        if z.imag == 0:
            return 0  # Undefined phase, return 0 as default
        elif z.imag > 0:
            return cmath.pi / 2  # 90 degrees
        else:
            return -cmath.pi / 2  # -90 degrees
    else:
        return cmath.atan2(z.imag, z.real)

import re

def clean_text(input_text):
    regex_pattern = re.compile('[^\w]')
    cleaned_text = regex_pattern.sub('', input_text)
    return cleaned_text

def factorial(start, end):
    res = 1
    while start <= end:
        res *= start
        start += 1
    return res

def sum_of_square(n):
    return factorial(n + 1, 2 * n) // factorial(1, n)


if __name__ == "__main__":
    pass
