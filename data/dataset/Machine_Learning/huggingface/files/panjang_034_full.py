from sklearn.preprocessing import StandardScaler
import math
from collections import Counter
from sklearn.linear_model import LogisticRegression
import random
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import joblib
from pathlib import Path


def convert_to_float(input_list):
    """
    Convert elements of tuples in a list to float if they are numeric.
    :param input_list: List of tuples containing mixed elements
    :return: String representation of the modified list
    """
    result = []
    for item in input_list:
        modified_tuple = tuple(
            float(element) if element.replace('.', '', 1).isdigit() else element
            for element in item
        )
        result.append(modified_tuple)
    return str(result)

def find_duplicates(elements):
    """
    Find duplicate elements in a list using a set for tracking.
    :param elements: The list to check for duplicates
    :return: A list of duplicate elements
    """
    seen = set()
    duplicates = set()
    for element in elements:
        if element in seen:
            duplicates.add(element)
        else:
            seen.add(element)
    return list(duplicates)

def add_str(test_tup, K):
    res = []
    for sub in test_tup:
        res.append(sub)
        res.append(K)
    return tuple(res)

def difference(n):
    """
    Calculate the difference based on a mathematical formula.
    :param n: The input number
    :return: The calculated result
    """
    # Calculate the sum of the first n natural numbers
    sum_n = sum(range(1, n + 1))
    # Calculate the result using the sum
    result = sum_n * (sum_n - 1)
    return result

def calculate_total(elements):
    """
    Calculate the sum of all elements in a list using the built-in sum function.
    :param elements: The list of numbers to sum
    :return: The total sum of the elements
    """
    return sum(elements)

def verify_element_in_tuple(test_tup, check_list):
    """
    Check if any element from the list exists in the tuple.
    :param test_tup: The tuple to check against
    :param check_list: The list of elements to verify
    :return: True if any element is found, False otherwise
    """
    return any(element in test_tup for element in check_list)

def Sort(sub_li):
    """
    Sort a list of sublists based on the second element of each sublist.
    :param sub_li: List of sublists to be sorted
    :return: Sorted list of sublists
    """
    for i in range(len(sub_li)):
        for j in range(i + 1, len(sub_li)):
            if sub_li[i][1] > sub_li[j][1]:
                sub_li[i], sub_li[j] = sub_li[j], sub_li[i]
    return sub_li

def eulerian_num(n, m):
    """
    Calculate the Eulerian number using an iterative approach.
    :param n: The total number of elements
    :param m: The number of ascents
    :return: The Eulerian number for n and m
    """
    if m >= n or n == 0:
        return 0
    if m == 0:
        return 1

    # Create a DP table to store intermediate results
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # Base cases
    for i in range(1, n + 1):
        dp[i][0] = 1

    # Fill the DP table iteratively
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            dp[i][j] = (i - j) * dp[i - 1][j - 1] + (j + 1) * dp[i - 1][j]

    return dp[n][m]

def remove_first_last_occurrence(text, char):
    """
    Removes the first and last occurrence of a character in a string.
    :param text: The input string
    :param char: The character to remove
    :return: The modified string
    """
    # Find the index of the first occurrence
    first_index = text.find(char)
    if first_index != -1:
        text = text[:first_index] + text[first_index + 1:]
    
    # Find the index of the last occurrence
    last_index = text.rfind(char)
    if last_index != -1:
        text = text[:last_index] + text[last_index + 1:]
    
    return text

def validate_number(num):
    """
    Validate if the number meets the specific digit frequency condition.
    :param num: The number to validate
    :return: True if the condition is met, False otherwise
    """
    digit_counts = {}
    for digit in str(num):
        if digit in digit_counts:
            digit_counts[digit] += 1
        else:
            digit_counts[digit] = 1
    
    for digit, count in digit_counts.items():
        if count > int(digit):
            return False
    return True


if __name__ == "__main__":
    pass
