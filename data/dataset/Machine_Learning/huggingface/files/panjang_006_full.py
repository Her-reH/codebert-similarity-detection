import json
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt
import random
from pathlib import Path
from collections import Counter
from sklearn.neighbors import KNeighborsClassifier
import os
import math
import joblib
import numpy as np


import math

def calculate_wind_chill(velocity, temperature):
    windchill = (13.12 + (0.6215 * temperature) - 
                 (11.37 * math.pow(velocity, 0.16)) + 
                 (0.3965 * temperature * math.pow(velocity, 0.16)))
    return round(windchill)

def calculate_min_swaps(array, size):
    zero_count = [0] * size
    swap_count = 0
    zero_count[size - 1] = 1 - array[size - 1]
    
    for i in range(size - 2, -1, -1):
        zero_count[i] = zero_count[i + 1]
        if array[i] == 0:
            zero_count[i] += 1
    
    for i in range(size):
        if array[i] == 1:
            swap_count += zero_count[i]
    
    return swap_count

def rearrange_bigger(n):
    digits = list(str(n))
    i = len(digits) - 2
    while i >= 0:
        if digits[i] < digits[i + 1]:
            subset = digits[i:]
            next_min = min(x for x in subset if x > subset[0])
            subset.remove(next_min)
            subset.sort()
            digits[i:] = [next_min] + subset
            return int("".join(digits))
        i -= 1
    return False

def super_sequence(X, Y, m, n):
    if m == 0:
        return n
    elif n == 0:
        return m
    else:
        if X[m - 1] == Y[n - 1]:
            return 1 + super_sequence(X, Y, m - 1, n - 1)
        else:
            return 1 + min(super_sequence(X, Y, m - 1, n), super_sequence(X, Y, m, n - 1))

def trapezium_area(side1, side2, h):
    return (side1 + side2) * h / 2

def calculate_hamming_distance(n):
    total = 0
    multiplier = 1
    while n >= multiplier:
        total += n // multiplier
        multiplier <<= 1
    return total

def is_triangle_isosceles(a, b, c):
    if a == b or b == c or c == a:
        return True
    return False

def verify_elements(test_list, K):
    for tup in test_list:
        if any(element != K for element in tup):
            return False
    return True

import math

def count_Divisors(n):
    count = 0
    limit = int(math.sqrt(n)) + 1
    i = 1
    while i <= limit:
        if n % i == 0:
            if n // i == i:
                count += 1
            else:
                count += 2
        i += 1
    return "Even" if count % 2 == 0 else "Odd"

def find_unique_char(s):
    freq = {}
    order = []
    for char in s:
        freq[char] = freq.get(char, 0) + 1
        if freq[char] == 1:
            order.append(char)
    for char in order:
        if freq[char] == 1:
            return char
    return None


if __name__ == "__main__":
    pass
