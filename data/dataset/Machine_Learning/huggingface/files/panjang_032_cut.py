import sys
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
import math
from sklearn.pipeline import Pipeline
from collections import Counter
from sklearn.preprocessing import StandardScaler
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier


def check_string(str1):
    messg = [
        lambda str1: any(x.isupper() for x in str1) or 'String must have 1 upper case character.',
        lambda str1: any(x.islower() for x in str1) or 'String must have 1 lower case character.',
        lambda str1: any(x.isdigit() for x in str1) or 'String must have 1 number.',
        lambda str1: len(str1) >= 7 or 'String length should be atleast 8.',
    ]
    result = [x for x in [i(str1) for i in messg] if x != True]
    if not result:
        result.append('Valid string.')
    return result

def min_val(listval):
    min_val = min(i for i in listval if isinstance(i, int))
    return min_val

def sum_list(lst1, lst2):
    res_list = [lst1[i] + lst2[i] for i in range(len(lst1))]
    return res_list

def is_Isomorphic(str1, str2):
    dict_str1 = {}
    dict_str2 = {}
    for i, value in enumerate(str1):
        dict_str1[value] = dict_str1.get(value, []) + [i]
    for j, value in enumerate(str2):
        dict_str2[value] = dict_str2.get(value, []) + [j]
    if sorted(dict_str1.values()) == sorted(dict_str2.values()):
        return True
    else:
        return False


if __name__ == "__main__":
    pass
