import numpy as np
from collections import Counter
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from pathlib import Path
import joblib
import random
import json


def next_power_of_two(n):
    if n != 0 and (n & (n - 1)) == 0:
        return n
    power = 1
    while n > 0:
        n = n // 2
        power *= 2
    return power

def rgb_to_hsv(red, green, blue):
    red, green, blue = red / 255.0, green / 255.0, blue / 255.0
    maximum = max(red, green, blue)
    minimum = min(red, green, blue)
    delta = maximum - minimum

    hue = 0
    if maximum != minimum:
        if maximum == red:
            hue = (60 * ((green - blue) / delta) + 360) % 360
        elif maximum == green:
            hue = (60 * ((blue - red) / delta) + 120) % 360
        elif maximum == blue:
            hue = (60 * ((red - green) / delta) + 240) % 360

    saturation = 0 if maximum == 0 else (delta / maximum) * 100
    value = maximum * 100

    return hue, saturation, value

def product_Equal(num):
    if num < 10:
        return False
    odd_product = 1
    even_product = 1
    for i, digit in enumerate(str(num)):
        if i % 2 == 0:
            odd_product *= int(digit)
        else:
            even_product *= int(digit)
    return odd_product == even_product

import re

def strip_extra_spaces(input_text):
    return re.sub(r'\s+', ' ', input_text)

import math

def sum_of_even_factors(num):
    if num % 2 != 0:
        return 0
    
    result = 1
    i = 2
    while i <= int(math.sqrt(num)):
        count = 0
        current_sum = 1
        current_term = 1
        while num % i == 0:
            count += 1
            num = num // i
            if i == 2 and count == 1:
                current_sum = 0
            current_term *= i
            current_sum += current_term
        result *= current_sum
        i += 1
    
    if num >= 2:
        result *= (1 + num)
    
    return result

def are_ends_equal(sub):
    return sub[0] == sub[-1]

def count_substrings_with_equal_ends(s):
    total = 0
    length = len(s)
    i = 0
    while i < length:
        j = 1
        while j <= length - i:
            if are_ends_equal(s[i:i+j]):
                total += 1
            j += 1
        i += 1
    return total


if __name__ == "__main__":
    pass
