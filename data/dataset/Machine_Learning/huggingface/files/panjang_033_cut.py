import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
import math
from pathlib import Path
from sklearn.linear_model import LogisticRegression


def count_Digit(n):
    # Initialize a counter to keep track of the number of digits
    count = 0
    # Loop until the number becomes zero
    while n != 0:
        # Remove the last digit from the number
        n //= 10
        # Increment the counter for each digit removed
        count += 1
    # Return the total count of digits
    return count

def remove_list_range(list1, leftrange, rigthrange):
    # Filter the list to include only sublists where all elements are within the specified range
    result = [i for i in list1 if (min(i) >= leftrange and max(i) <= rigthrange)]
    # Return the filtered list
    return result

def find_fixed_point(arr, n):
    # Iterate through the array to find a fixed point
    for i in range(n):
        # Check if the current index matches the array value
        if arr[i] is i:
            # Return the index if a fixed point is found
            return i
    # Return -1 if no fixed point exists
    return -1

def series_sum(number):
    # Initialize the total sum to zero
    total = 0
    # Calculate the sum of squares using the formula
    total = (number * (number + 1) * (2 * number + 1)) / 6
    # Return the computed total
    return total

def even_num(x):
    # Check if the number is divisible by 2
    if x % 2 == 0:
        # Return True if it's even
        return True
    else:
        # Return False if it's odd
        return False

def concatenate_strings(test_tup1, test_tup2):
    # Combine corresponding elements from both tuples into a new tuple
    res = tuple(ele1 + ele2 for ele1, ele2 in zip(test_tup1, test_tup2))
    # Return the resulting tuple
    return (res)

def Find_Max_Length(lst):
    # Determine the maximum length of elements in the list
    maxLength = max(len(x) for x in lst)
    # Return the calculated maximum length
    return maxLength

def check_Odd_Parity(x): 
    # Initialize a counter to track the number of set bits
    parity = 0
    # Loop until all bits are processed
    while (x != 0): 
        # Clear the least significant set bit
        x = x & (x - 1) 
        # Increment the parity counter
        parity += 1
    # Check if the parity count is odd
    if (parity % 2 == 1): 
        # Return True if parity is odd
        return True
    else: 
        # Return False if parity is even
        return False


if __name__ == "__main__":
    pass
