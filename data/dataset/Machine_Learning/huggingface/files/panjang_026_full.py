import pandas as pd
import json
from sklearn.ensemble import RandomForestClassifier
import sys
import joblib
from sklearn.preprocessing import StandardScaler
import os
import math
from sklearn.pipeline import Pipeline


def digit_sum(num):
    total = 0
    while num > 0:
        total += num % 10
        num = num // 10
    return total

def find_kth_element(arr1, arr2, m, n, k):
    merged = []
    idx1, idx2 = 0, 0

    while idx1 < m and idx2 < n:
        if arr1[idx1] <= arr2[idx2]:
            merged.append(arr1[idx1])
            idx1 += 1
        else:
            merged.append(arr2[idx2])
            idx2 += 1

    if idx1 < m:
        merged.extend(arr1[idx1:])
    elif idx2 < n:
        merged.extend(arr2[idx2:])

    return merged[k - 1]

def calculate_arc_length(diameter, angle):
    import math
    if angle >= 360:
        return None
    circumference = math.pi * diameter
    arc = circumference * (angle / 360)
    return arc

def length_of_last_word(s):
    count = 0
    trimmed = s.strip()
    i = len(trimmed) - 1
    while i >= 0 and trimmed[i] != " ":
        count += 1
        i -= 1
    return count

def is_unique_element(arr, n):
    unique_set = set(arr)
    return 'YES' if len(unique_set) == 1 else 'NO'

def combine(list1, list2):
    merged = []
    while list1 and list2:
        if list1[0] <= list2[0]:
            merged.append(list1.pop(0))
        else:
            merged.append(list2.pop(0))
    merged.extend(list1 if list1 else list2)
    return merged

def sort_merge(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = sort_merge(arr[:mid])
    right = sort_merge(arr[mid:])
    return combine(left, right)

def check_uniform_string(s):
    first_char = s[0]
    for char in s[1:]:
        if char != first_char:
            return False
    return True

def count_substrings(s):
    length = len(s)
    total = 0
    for i in range(1, length + 1):
        total += i
    return total

from collections import OrderedDict

def remove_duplicates(text):
    words = text.split()
    unique_words = []
    for word in words:
        if word not in unique_words:
            unique_words.append(word)
    return ' '.join(unique_words)


if __name__ == "__main__":
    pass
