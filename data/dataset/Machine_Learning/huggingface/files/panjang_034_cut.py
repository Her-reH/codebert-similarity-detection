from sklearn.linear_model import LogisticRegression
import joblib
import random
from sklearn.model_selection import train_test_split
from pathlib import Path
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from collections import Counter
import numpy as np
import math


def convert_to_float(input_list):
    result = []
    for item in input_list:
        processed = []
        for element in item:
            if element.isalpha():
                processed.append(element)
            else:
                processed.append(float(element))
        result.append(tuple(processed))
    return str(result)

def FindDuplicates(lst):
    duplicates = set()
    length = len(lst)
    i = 0
    while i < length:
        j = i + 1
        while j < length:
            if lst[i] == lst[j] and lst[i] not in duplicates:
                duplicates.add(lst[i])
            j += 1
        i += 1
    return list(duplicates)

def add_str(test_tup, K):
    res = []
    for sub in test_tup:
        res.append(sub)
        res.append(K)
    return tuple(res)

def difference(n):
    """
    Calculate the difference based on the given formula.
    :param n: The input number
    :return: The calculated result
    """
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    
    sum_of_numbers = 0
    for i in range(1, n + 1):
        sum_of_numbers += i
    
    result = sum_of_numbers * (sum_of_numbers - 1)
    return result

def calculate_total(numbers):
    total = 0
    i = 0
    while i < len(numbers):
        total += numbers[i]
        i += 1
    return total

def check_element(test_tup, check_list):
    return any(ele in test_tup for ele in check_list)

def SortList(items):
    """
    Sorts a list of sublists based on the second element of each sublist.
    :param items: The list of sublists to be sorted
    :return: The sorted list of sublists
    """
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i][1] > items[j][1]:
                items[i], items[j] = items[j], items[i]
    return items


if __name__ == "__main__":
    pass
