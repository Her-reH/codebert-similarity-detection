from collections import Counter
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import random
import json
import joblib
from sklearn.model_selection import train_test_split
import numpy as np
from pathlib import Path
import pandas as pd
from sklearn.linear_model import LogisticRegression


def next_Power_Of_2(n):
    count = 0
    if (n and not(n & (n - 1))):
        return n
    while(n != 0):
        n >>= 1
        count += 1
    return 1 << count

def rgb_to_hsv(r, g, b):
    r, g, b = r/255.0, g/255.0, b/255.0
    mx = max(r, g, b)
    mn = min(r, g, b)
    df = mx - mn
    if mx == mn:
        h = 0
    elif mx == r:
        h = (60 * ((g - b) / df) + 360) % 360
    elif mx == g:
        h = (60 * ((b - r) / df) + 120) % 360
    elif mx == b:
        h = (60 * ((r - g) / df) + 240) % 360
    if mx == 0:
        s = 0
    else:
        s = (df / mx) * 100
    v = mx * 100
    return h, s, v

def product_Equal(n): 
    if n < 10: 
        return False
    prodOdd = 1; prodEven = 1
    while n > 0: 
        digit = n % 10
        prodOdd *= digit 
        n = n // 10
        if n == 0: 
            break 
        digit = n % 10
        prodEven *= digit 
        n = n // 10
    if prodOdd == prodEven: 
        return True
    return False

import re

def remove_spaces(text):
    return (re.sub(' +',' ',text))


if __name__ == "__main__":
    pass
