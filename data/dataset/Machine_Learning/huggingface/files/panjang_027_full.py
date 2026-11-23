from sklearn.pipeline import Pipeline
import joblib
import numpy as np
import sys
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from collections import Counter
import random
import json
from pathlib import Path


import sys

def find_closest_elements(arr1, arr2, arr3, len1, len2, len3):
    min_diff = sys.maxsize
    idx1 = idx2 = idx3 = 0
    i = j = k = 0

    while i < len1 and j < len2 and k < len3:
        current_min = min(arr1[i], arr2[j], arr3[k])
        current_max = max(arr1[i], arr2[j], arr3[k])
        current_diff = current_max - current_min

        if current_diff < min_diff:
            min_diff = current_diff
            idx1, idx2, idx3 = i, j, k

        if min_diff == 0:
            break

        if arr1[i] == current_min:
            i += 1
        elif arr2[j] == current_min:
            j += 1
        else:
            k += 1

    return arr1[idx1], arr2[idx2], arr3[idx3]

def count_inversions(array, size):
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

import math

def first_Digit(n):
    fact = 1
    i = 2
    while i <= n:
        fact *= i
        while fact % 10 == 0:
            fact //= 10
        i += 1
    while fact >= 10:
        fact //= 10
    return math.floor(fact)

def find_first_even(nums):
    for num in nums:
        if num % 2 == 0:
            return num
    return -1

def compute_maximum_sum(num):
    results = [0, 1]
    index = 2
    while index <= num:
        current_max = max(index, (results[index // 2] +
                                   results[index // 3] +
                                   results[index // 4] +
                                   results[index // 5]))
        results.append(current_max)
        index += 1
    return results[num]

def filter_oddnumbers(nums):
    odd_nums = [num for num in nums if num % 2 == 1]
    return odd_nums

def Verify_Answer(x, y, z):
    return "Yes" if x == z else "No"

def highest_Power_of_2(n):
    res = 0
    i = n
    while i > 0:
        if (i & (i - 1)) == 0:
            res = i
            break
        i -= 1
    return res

def zip_tuples(tuple1, tuple2):
    result = []
    index = 0
    while index < len(tuple1):
        result.append((tuple1[index], tuple2[index % len(tuple2)]))
        index += 1
    return result

def greatest_common_divisor(a, b):
    if b == 0:
        return a
    else:
        return greatest_common_divisor(b, a % b)

def are_coprime(num1, num2):
    return greatest_common_divisor(num1, num2) == 1

def longest_consecutive_subsequence(arr, n):
    max_length = 0
    current_length = 0
    arr = sorted(arr)
    unique_elements = [arr[0]]
    
    for i in range(1, n):
        if arr[i] != arr[i - 1]:
            unique_elements.append(arr[i])
    
    for i in range(len(unique_elements)):
        if i > 0 and unique_elements[i] == unique_elements[i - 1] + 1:
            current_length += 1
        else:
            current_length = 1
        max_length = max(max_length, current_length)
    
    return max_length


if __name__ == "__main__":
    pass
