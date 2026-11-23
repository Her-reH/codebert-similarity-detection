from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from collections import Counter
from pathlib import Path
import random
import joblib
import numpy as np
import sys
from sklearn.pipeline import Pipeline
import json


import sys

def locate_nearest(arr1, arr2, arr3, len1, len2, len3): 
    min_diff = sys.maxsize 
    idx1 = 0
    idx2 = 0
    idx3 = 0
    i = 0
    j = 0
    l = 0
    while(i < len1 and j < len2 and l < len3): 
        smallest = min(arr1[i], min(arr2[j], arr3[l])) 
        largest = max(arr1[i], max(arr2[j], arr3[l])); 
        if largest - smallest < min_diff: 
            idx1 = i 
            idx2 = j 
            idx3 = l 
            min_diff = largest - smallest; 
        if min_diff == 0: 
            break
        if arr1[i] == smallest: 
            i = i + 1
        elif arr2[j] == smallest: 
            j = j + 1
        else: 
            l = l + 1
    return arr1[idx1], arr2[idx2], arr3[idx3]

def count_inversions(array, size):
    inversion_count = 0
    for outer in range(size):
        for inner in range(outer + 1, size):
            if array[outer] > array[inner]:
                inversion_count += 1
    return inversion_count

import math

def leading_digit(num):
    product = 1
    for j in range(2, num + 1):
        product = product * j
        while (product % 10 == 0):
            product = int(product / 10)
    while (product >= 10):
        product = int(product / 10)
    return math.floor(product)

def find_initial_even(numbers):
    initial_even = next((num for num in numbers if num % 2 == 0), -1)
    return initial_even

def find_maximum_sum(length):
    results = list()
    results.append(0)
    results.append(1)
    index = 2
    while index < length + 1:
        results.append(max(index, (results[int(index / 2)] +
                                   results[int(index / 3)] +
                                   results[int(index / 4)] +
                                   results[int(index / 5)])))
        index += 1
    return results[length]

def extract_odds(numbers):
    odd_numbers = list(filter(lambda y: y % 2 != 0, numbers))
    return odd_numbers

def Verify_Answer(x, y, z):
    if (x == z):
        return "Yes"
    else:
        return "No"


if __name__ == "__main__":
    pass
