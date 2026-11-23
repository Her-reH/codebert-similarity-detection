from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from collections import Counter
import pandas as pd
import os
import joblib
import math
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
import json


def string_to_tuple(input_str):
    elements = input_str.split(', ')
    result = tuple(int(element) for element in elements)
    return result

def calculate_cube_volume(side_length):
    return side_length ** 3

def verify_concatenation(s1, s2):
    len1 = len(s1)
    len2 = len(s2)
    if len1 % len2 != 0:
        return False
    i = 0
    while i < len1:
        if s1[i] != s2[i % len2]:
            return False
        i += 1
    return True

def count_unique_sublists(input_list):
    frequency_map = {}
    for sublist in input_list:
        key = tuple(sublist)
        if key not in frequency_map:
            frequency_map[key] = 0
        frequency_map[key] += 1
    return frequency_map

def calculate_prime_sum(N):
    prime_sums = [0] * (N + 1)
    i = 2
    while i <= N:
        if prime_sums[i] == 0:
            j = i
            while j <= N:
                prime_sums[j] += i
                j += i
        i += 1
    return prime_sums[N]

def min_product_tuple(list1):
    min_value = float('inf')
    for x, y in list1:
        product = abs(x * y)
        if product < min_value:
            min_value = product
    return min_value

def count_char(s, c):
    res = 0
    i = 0
    while i < len(s):
        if s[i] == c:
            res += 1
        i += 1
    return res

def find_first_odd(nums):
    for num in nums:
        if num % 2 != 0:
            return num
    return -1


if __name__ == "__main__":
    pass
