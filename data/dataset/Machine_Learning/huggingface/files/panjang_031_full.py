from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from collections import Counter
from sklearn.preprocessing import StandardScaler
import os
import random
import joblib
import sys
import math


import math
import sys

def sd_calc(data):
    # Determine the number of elements in the dataset
    n = len(data)
    # If the dataset has one or fewer elements, return 0.0
    if n <= 1:
        return 0.0
    # Calculate the mean and initialize standard deviation
    mean, sd = avg_calc(data), 0.0
    # Compute the sum of squared differences from the mean
    for el in data:
        sd += (float(el) - mean)**2
    # Calculate the standard deviation
    sd = math.sqrt(sd / float(n-1))
    return sd

def avg_calc(ls):
    # Determine the number of elements in the list
    n, mean = len(ls), 0.0
    # If the list has one or fewer elements, return the first element
    if n <= 1:
        return ls[0]
    # Compute the sum of all elements
    for el in ls:
        mean = mean + float(el)
    # Calculate the mean
    mean = mean / float(n)
    return mean

def remove_even(str1):
    # Initialize an empty string to store the result
    str2 = ''
    # Iterate through the string, starting from index 1
    for i in range(1, len(str1) + 1):
        # Check if the current index is odd
        if(i % 2 != 0):
            # Append the character at the odd index to the result string
            str2 = str2 + str1[i - 1]
    # Return the final string with even-indexed characters removed
    return str2

def sum(a, b):
    # Initialize the sum variable to store the result
    sum = 0
    # Iterate through numbers from 1 to the smaller of a and b
    for i in range(1, min(a, b)):
        # Check if i is a common divisor of both a and b
        if (a % i == 0 and b % i == 0):
            # Add the common divisor to the sum
            sum += i
    # Return the total sum of common divisors
    return sum

def centered_hexagonal_number(n):
    # Computes the nth centered hexagonal number
    # Formula: 3 * n * (n - 1) + 1
    return 3 * n * (n - 1) + 1

def average_Even(n):
    # Check if the input is odd; if so, return an error message
    if (n % 2 != 0):
        return ("Invalid Input")
        return -1
    # Initialize sum and count variables
    sm = 0
    count = 0
    # Loop through even numbers starting from n down to 2
    while (n >= 2):
        count = count + 1
        sm = sm + n
        n = n - 2
    # Return the average of the even numbers
    return sm // count

def tuple_to_dict(test_tup):
    # Convert the tuple into a dictionary by pairing elements in twos
    res = dict(test_tup[idx : idx + 2] for idx in range(0, len(test_tup), 2))
    # Return the resulting dictionary
    return (res)

def counting_sort(my_list):
    # Determine the maximum value in the list
    max_value = 0
    for i in range(len(my_list)):
        if my_list[i] > max_value:
            max_value = my_list[i]
    
    # Create a list of buckets to count occurrences of each value
    buckets = [0] * (max_value + 1)
    for i in my_list:
        buckets[i] += 1
    
    # Reconstruct the sorted list using the bucket counts
    i = 0
    for j in range(max_value + 1):
        for a in range(buckets[j]):
            my_list[i] = j
            i += 1
    
    # Return the sorted list
    return my_list

def max_len_sub(arr, n):
    # Initialize a list to store the maximum length subsequence values
    mls = []
    # Initialize a variable to track the maximum length found
    max = 0
    # Populate the mls list with 1s for each element in the array
    for i in range(n):
        mls.append(1)
    # Iterate through the array to find the maximum length subsequence
    for i in range(n):
        for j in range(i):
            # Check if the difference between elements is <= 1 and update mls[i]
            if (abs(arr[i] - arr[j]) <= 1 and mls[i] < mls[j] + 1):
                mls[i] = mls[j] + 1
    # Determine the maximum value in the mls list
    for i in range(n):
        if (max < mls[i]):
            max = mls[i]
    # Return the maximum length found
    return max


if __name__ == "__main__":
    pass
