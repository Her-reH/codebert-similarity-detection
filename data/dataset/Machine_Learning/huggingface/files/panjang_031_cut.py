from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys
import joblib
import random
from sklearn.ensemble import RandomForestClassifier
from pathlib import Path
import os
from sklearn.preprocessing import StandardScaler
from collections import Counter
import math
import matplotlib.pyplot as plt


import math

def calculate_standard_deviation(values):
    count = len(values)
    if count < 2:
        return 0.0
    average = calculate_mean(values)
    variance = sum((float(value) - average) ** 2 for value in values) / (count - 1)
    return math.sqrt(variance)

def calculate_mean(numbers):
    total = 0.0
    size = len(numbers)
    if size == 0:
        return 0.0
    for number in numbers:
        total += float(number)
    return total / size

def remove_odd_chars(s):
    result = ''
    i = 0
    while i < len(s):
        if i % 2 == 0:
            result += s[i]
        i += 1
    return result

def calculate_sum(x, y):
    total = 0
    i = 1
    while i < min(x, y):
        if x % i == 0 and y % i == 0:
            total += i
        i += 1
    return total

def calculate_hexagonal(n):
    return 1 + 3 * n * (n - 1)

def calculate_even_average(num):
    if num % 2 != 0:
        return "Invalid Input"
    
    total_sum = 0
    even_count = 0
    
    for i in range(num, 1, -2):
        even_count += 1
        total_sum += i
    
    return total_sum // even_count


if __name__ == "__main__":
    pass
