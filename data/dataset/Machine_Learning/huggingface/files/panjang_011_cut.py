import json
from sklearn.ensemble import RandomForestClassifier
from collections import Counter
import sys
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import joblib


import bisect

def right_insertion(a, x):
    i = bisect.bisect_right(a, x)
    return i

def lcm(x, y):
    if x > y:
        z = x
    else:
        z = y
    while(True):
        if((z % x == 0) and (z % y == 0)):
            lcm = z
            break
        z += 1
    return lcm

def min_length(list1):
    min_length = min(len(x) for x in list1)
    min_list = min((x) for x in list1)
    return (min_length, min_list)

def extract_column(list1, n):
    result = [i.pop(n) for i in list1]
    return result

def len_log(list1):
    max=len(list1[0])
    for i in list1:
        if len(i)>max:
            max=len(i)
    return max

import math

def get_sum(n):
    sum = 0
    i = 1
    while i <= (math.sqrt(n)):
        if n % i == 0:
            if n / i == i:
                sum = sum + i
            else:
                sum = sum + i
                sum = sum + (n / i)
        i = i + 1
    sum = sum - n
    return sum

def check_abundant(n):
    if (get_sum(n) > n):
        return True
    else:
        return False

def index_multiplication(test_tup1, test_tup2):

  res = tuple(tuple(a * b for a, b in zip(tup1, tup2))

   for tup1, tup2 in zip(test_tup1, test_tup2))

  return (res)

def tup_string(tup1):
    str = ''.join(tup1)
    return str

def last(n):
    return n[-1]
def sort_list_last(tuples):
    return sorted(tuples, key=last)

import cmath

def convert(numbers):
    num = cmath.polar(numbers)
    return (num)

def odd_bit_set_number(n):
    count = 0; res = 0; temp = n
    while temp > 0:
        if count % 2 == 0:
            res |= (1 << count)
        count += 1
        temp >>= 1
    return (n | res)

import re

def text_match(text):
    patterns = '^[a-z]+_[a-z]+$'
    if re.search(patterns, text):
        return ('Found a match!')
    else:
        return ('Not matched!')


if __name__ == "__main__":
    pass
