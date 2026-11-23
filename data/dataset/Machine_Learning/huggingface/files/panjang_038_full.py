from pathlib import Path
from sklearn.model_selection import train_test_split
import math
import os
import json
import sys
import joblib
from collections import Counter
import numpy as np


def chinese_zodiac(year):
    zodiac_signs = [
        'Dragon', 'Snake', 'Horse', 'sheep', 'Monkey', 
        'Rooster', 'Dog', 'Pig', 'Rat', 'Ox', 'Tiger', 'Hare'
    ]
    index = (year - 2000) % 12
    return zodiac_signs[index]

def divide_lists(list1, list2):
    """
    Divide corresponding elements of two lists.
    :param list1: The first list of numbers
    :param list2: The second list of numbers
    :return: A list of results from dividing elements of list1 by list2
    """
    result = []
    for i in range(len(list1)):
        result.append(list1[i] / list2[i])
    return result

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left_child = None
        self.right_child = None

def compute_depth(node):
    if not node:
        return 0
    left_depth = compute_depth(node.left_child)
    right_depth = compute_depth(node.right_child)
    return max(left_depth, right_depth) + 1

def check_balance(node):
    if not node:
        return True
    left_depth = compute_depth(node.left_child)
    right_depth = compute_depth(node.right_child)
    if abs(left_depth - right_depth) > 1:
        return False
    return check_balance(node.left_child) and check_balance(node.right_child)

def radix_sort(arr):
    def counting_sort(arr, exp):
        n = len(arr)
        output = [0] * n
        count = [0] * 10

        for i in range(n):
            index = (arr[i] // exp) % 10
            count[index] += 1

        for i in range(1, 10):
            count[i] += count[i - 1]

        i = n - 1
        while i >= 0:
            index = (arr[i] // exp) % 10
            output[count[index] - 1] = arr[i]
            count[index] -= 1
            i -= 1

        for i in range(n):
            arr[i] = output[i]

    max_num = max(arr)
    exp = 1
    while max_num // exp > 0:
        counting_sort(arr, exp)
        exp *= 10

    return arr


if __name__ == "__main__":
    pass
