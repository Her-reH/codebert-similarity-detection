import json
from sklearn.pipeline import Pipeline
import os
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
import joblib
from sklearn.linear_model import LogisticRegression
import pandas as pd


def sum_of_alternates(test_tuple):
    sum1 = 0
    sum2 = 0
    for idx, ele in enumerate(test_tuple):
        if idx % 2:
            sum1 += ele
        else:
            sum2 += ele
    return ((sum1),(sum2))

def rev(num):    
    rev_num = 0
    while (num > 0):  
        rev_num = (rev_num * 10 + num % 10) 
        num = num // 10  
    return rev_num  

def check(n):    
    return (2 * rev(n) == n + 1)

def int_to_roman(num):
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    syb = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    roman_num = ''
    i = 0
    while num > 0:
        for _ in range(num // val[i]):
            roman_num += syb[i]
            num -= val[i]
        i += 1
    return roman_num

def find_longest_repeating_subseq(str): 
    n = len(str) 
    dp = [[0 for k in range(n+1)] for l in range(n+1)] 
    for i in range(1, n+1): 
        for j in range(1, n+1): 
            if (str[i-1] == str[j-1] and i != j): 
                dp[i][j] = 1 + dp[i-1][j-1] 
            else: 
                dp[i][j] = max(dp[i][j-1], dp[i-1][j]) 
    return dp[n][n]

def neg_count(list):

  neg_count= 0

  for num in list: 

    if num <= 0: 

      neg_count += 1

  return neg_count

def count_no(A, N, L, R):
    count = 0
    for i in range(L, R + 1):
        if (i % A != 0):
            count += 1
        if (count == N):
            break
    return (i)

def Convert(string):
    li = list(string.split(" "))
    return li

def find_Extra(arr1, arr2, n):
    for i in range(0, n):
        if arr1[i] != arr2[i]:
            return i
    return n

def find_peak_util(arr, low, high, n): 
    mid = low + (high - low)/2 
    mid = int(mid) 
    if ((mid == 0 or arr[mid - 1] <= arr[mid]) and 
        (mid == n - 1 or arr[mid + 1] <= arr[mid])): 
        return mid 
    elif (mid > 0 and arr[mid - 1] > arr[mid]): 
        return find_peak_util(arr, low, (mid - 1), n) 
    else: 
        return find_peak_util(arr, (mid + 1), high, n) 

def find_peak(arr, n): 
    return find_peak_util(arr, 0, n - 1, n)

def add_tuple_to_list(input_list: list, input_tuple: tuple) -> list:
    """
    Adds the given tuple to the given list and returns the updated list.

    Parameters:
    input_list (list): The list to which the tuple will be added.
    input_tuple (tuple): The tuple to be added to the list.

    Returns:
    list: The updated list with the tuple added.
    """
    # Edge case: If the input list is not a list, raise an error
    if not isinstance(input_list, list):
        raise TypeError("The first argument must be a list.")

    # Edge case: If the input tuple is not a tuple, raise an error
    if not isinstance(input_tuple, tuple):
        raise TypeError("The second argument must be a tuple.")

    # Add the tuple to the list
    input_list.append(input_tuple)

    # Return the updated list
    return input_list


# Example usage and testing
if __name__ == "__main__":
    # Test case 1: Normal case
    my_list = [1, 2, 3]
    my_tuple = (4, 5)
    result = add_tuple_to_list(my_list, my_tuple)
    print(f"Test case 1: {result}")  # Expected: [1, 2, 3, (4, 5)]

    # Test case 2: Empty list
    my_list = []
    my_tuple = (1, 2)
    result = add_tuple_to_list(my_list, my_tuple)
    print(f"Test case 2: {result}")  # Expected: [(1, 2)]

    # Test case 3: Empty tuple
    my_list = [1, 2, 3]
    my_tuple = ()
    result = add_tuple_to_list(my_list, my_tuple)
    print(f"Test case 3: {result}")  # Expected: [1, 2, 3, ()]

    # Test case 4: Invalid input (non-list)
    try:
        my_list = "not a list"
        my_tuple = (1, 2)
        result = add_tuple_to_list(my_list, my_tuple)
    except TypeError as e:
        print(f"Test case 4: {e}")  # Expected: The first argument must be a list.

    # Test case 5: Invalid input (non-tuple)
    try:
        my_list = [1, 2, 3]
        my_tuple = "not a tuple"
        result = add_tuple_to_list(my_list, my_tuple)
    except TypeError as e:
        print(f"Test case 5: {e}")  # Expected: The second argument must be a tuple.


if __name__ == "__main__":
    pass
