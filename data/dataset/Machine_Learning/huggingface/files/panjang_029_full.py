import pandas as pd
import joblib
import os
from sklearn.linear_model import LogisticRegression
import json
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.neighbors import KNeighborsClassifier


def sum_of_alternates(test_tuple):
    sum_even = 0
    sum_odd = 0
    for index, value in enumerate(test_tuple):
        if index % 2 == 0:
            sum_even += value
        else:
            sum_odd += value
    return (sum_odd, sum_even)

def rev(num):
    reversed_num = 0
    while num > 0:
        remainder = num % 10
        reversed_num = reversed_num * 10 + remainder
        num = num // 10
    return reversed_num

def check(n):
    reversed_value = rev(n)
    return (2 * reversed_value == n + 1)

def int_to_roman(num):
    syb = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    roman_num = ''
    i = 0
    
    while num > 0:
        count = num // val[i]
        if count > 0:
            roman_num += syb[i] * count
            num -= val[i] * count
        i += 1
    
    return roman_num

def find_longest_repeating_subseq(s):
    length = len(s)
    # Initialize the DP table
    dp_table = [[0] * (length + 1) for _ in range(length + 1)]
    
    # Fill the DP table
    for row in range(1, length + 1):
        for col in range(1, length + 1):
            # Check if characters match and indices are different
            if s[row - 1] == s[col - 1] and row != col:
                dp_table[row][col] = dp_table[row - 1][col - 1] + 1
            else:
                dp_table[row][col] = max(dp_table[row][col - 1], dp_table[row - 1][col])
    
    # Return the result
    return dp_table[length][length]

def neg_count(list):
    # Initialize the counter
    neg_count = 0
    
    # Iterate through the list
    for num in list:
        # Check if the number is less than or equal to zero
        if num <= 0:
            # Increment the counter
            neg_count = neg_count + 1
    
    # Return the final count
    return neg_count

def count_no(A, N, L, R):
    count = 0
    result = L  # Initialize result with L
    for i in range(L, R + 1):
        if count == N:
            break
        if i % A != 0:
            count += 1
        result = i  # Update result with current i
    return result

def Convert(string):
    # Split the string into a list of words
    words = string.split(" ")
    # Return the resulting list
    return words

def find_Extra(arr1, arr2, n):
    index = n  # Default return value if no mismatch is found
    for i in range(n):
        if arr1[i] != arr2[i]:
            index = i  # Update index if mismatch is found
            break  # Exit loop early once mismatch is found
    return index

def find_peak_util(arr, low, high, n):
    # Calculate the middle index
    mid = int(low + (high - low) / 2)
    
    # Check if mid is a peak
    if (mid == 0 or arr[mid - 1] <= arr[mid]) and (mid == n - 1 or arr[mid + 1] <= arr[mid]):
        return mid
    
    # If the left neighbor is greater, search the left half
    if mid > 0 and arr[mid - 1] > arr[mid]:
        return find_peak_util(arr, low, mid - 1, n)
    
    # Otherwise, search the right half
    return find_peak_util(arr, mid + 1, high, n)

def find_peak(arr, n):
    # Start the search from the entire array
    return find_peak_util(arr, 0, n - 1, n)


if __name__ == "__main__":
    pass
