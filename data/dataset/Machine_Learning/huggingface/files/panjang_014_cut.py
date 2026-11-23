from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.linear_model import LogisticRegression
from pathlib import Path
import os
import joblib
import numpy as np
import sys
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import pandas as pd
import random
import matplotlib.pyplot as plt


def max_val(listval):
    # This function finds the maximum integer value in a list
    # listval: input list containing mixed types
    # Returns: the largest integer in the list
    max_val = max(i for i in listval if isinstance(i, int))
    # Return the maximum integer value
    return max_val

def check_value(dict, n):
    # Verify if all values in the dictionary are equal to n
    result = all(x == n for x in dict.values())
    # Return the boolean result
    return result

def access_key(ditionary, key):
    # Retrieve the key at the specified index from the dictionary's keys
    return list(ditionary)[key]

def is_Sum_Of_Powers_Of_Two(n):
    # Check if the number is odd
    if (n % 2 == 1):
        # If odd, it cannot be a sum of powers of two
        return False
    else:
        # If even, it can be expressed as a sum of powers of two
        return True

def kth_element(arr, n, k):
    # Iterate through the array to perform sorting
    for i in range(n):
        # Compare adjacent elements and swap if necessary
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    # Return the k-th smallest element
    return arr[k-1]

def merge_dict(d1, d2):
    # Create a copy of the first dictionary
    d = d1.copy()
    # Update the copy with the second dictionary's key-value pairs
    d.update(d2)
    # Return the merged dictionary
    return d

def remove_spaces(str1):
    # Eliminate all spaces from the input string
    str1 = str1.replace(' ','')
    # Return the modified string
    return str1

def circle_circumference(r):
    # Compute the perimeter of a circle using its radius
    perimeter = 2 * 3.1415 * r
    # Return the calculated perimeter
    return perimeter

def remove_odd(str1):
    # Initialize an empty string to store the result
    str2 = ''
    # Iterate through the string indices starting from 1
    for i in range(1, len(str1) + 1):
        # Check if the index is even
        if(i % 2 == 0):
            # Append the character at the even index to the result string
            str2 = str2 + str1[i - 1]
    # Return the final string with odd-indexed characters removed
    return str2

def convert(list):
    # Convert each element in the list to a string
    s = [str(i) for i in list]
    # Join the string elements and convert to an integer
    res = int("".join(s))
    # Return the resulting integer
    return (res)


if __name__ == "__main__":
    pass
