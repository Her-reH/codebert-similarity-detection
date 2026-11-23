from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from pathlib import Path
from collections import Counter
from sklearn.neighbors import KNeighborsClassifier
import random
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import numpy as np


def binomial_coefficient(n, k):
    # Initialize a 2D list with zeros
    dp = [[0] * (k + 1) for _ in range(n + 1)]
    
    # Fill the dp table using dynamic programming
    for i in range(n + 1):
        for j in range(min(i, k) + 1):
            if j == 0 or j == i:
                dp[i][j] = 1
            else:
                dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
    
    return dp[n][k]

def lobb_number(n, m):
    # Calculate the Lobb number using the binomial coefficient
    return ((2 * m + 1) * binomial_coefficient(2 * n, m + n)) / (m + n + 1)

from array import array

def count_zeros(numbers):
    total = len(numbers)
    zero_counter = 0
    for num in numbers:
        zero_counter += 1 if num == 0 else 0
    return round(zero_counter / total, 2)

def check_monthnumber(monthname3):
    months_with_30_days = ["April", "June", "September", "November"]
    return monthname3 in months_with_30_days

def check_palindrome(num):
    """
    Check if a number is a palindrome.
    :param num: The number to check
    :return: True if the number is a palindrome, False otherwise
    """
    original_num = num
    reversed_num = 0
    while num > 0:
        reversed_num = reversed_num * 10 + num % 10
        num = num // 10
    return original_num == reversed_num

def find_largest_palindrome(arr, size):
    """
    Find the largest palindrome in a sorted array.
    :param arr: The array of numbers
    :param size: The size of the array
    :return: The largest palindrome in the array, or -1 if none exists
    """
    arr.sort()
    for i in range(size - 1, -1, -1):
        if check_palindrome(arr[i]):
            return arr[i]
    return -1

def check_identical(list_a, list_b):
    if len(list_a) != len(list_b):
        return False
    for i in range(len(list_a)):
        if list_a[i] != list_b[i]:
            return False
    return True

def find_smallest_multiple(n):
    if n <= 2:
        return n
    
    factors = [num for num in range(n, 1, -1) if num * 2 > n]
    multiple = n * 2
    
    while True:
        divisible = True
        for factor in factors:
            if multiple % factor != 0:
                divisible = False
                break
        
        if divisible:
            return multiple
        else:
            multiple += n


if __name__ == "__main__":
    pass
