import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys
from sklearn.linear_model import LogisticRegression
import os
import joblib
import numpy as np


def replace_char(input_str, old_char, new_char):
    # This function replaces all occurrences of old_char with new_char in input_str
    # input_str: the original string
    # old_char: the character to be replaced
    # new_char: the character to replace old_char with
    # Returns: the modified string
    modified_str = input_str.replace(old_char, new_char)
    return modified_str

import math

def tn_gp(a, n, r):
    # Compute the nth term of a geometric progression
    # a: first term, n: term number, r: common ratio
    tn = a * (math.pow(r, n - 1))
    # Return the calculated nth term
    return tn

def div_of_nums(nums, m, n):
    # Filter numbers divisible by either m or n
    result = list(filter(lambda x: (x % m == 0 or x % n == 0), nums))
    # Return the filtered list
    return result

def max_length_list(input_list):
    # Determine the length of the longest sublist in the input list
    max_length = max(len(x) for x in input_list)   
    # Find the sublist with the maximum length
    max_list = max(input_list, key=lambda i: len(i))    
    # Return the length of the longest sublist and the sublist itself
    return (max_length, max_list)

def max_of_three(num1, num2, num3):
    # Check if the first number is the largest
    if (num1 >= num2) and (num1 >= num3):
       lnum = num1
    # Check if the second number is the largest
    elif (num2 >= num1) and (num2 >= num3):
       lnum = num2
    # Otherwise, the third number is the largest
    else:
       lnum = num3
    # Return the largest number found
    return lnum

def floor_Min(A, B, N):
    # Determine the maximum value between B-1 and N
    x = max(B - 1, N)
    # Compute and return the floor of (A * x) divided by B
    return (A * x) // B

def dog_age(h_age):
    # Check if the human age is negative
    if h_age < 0:
        exit()  # Exit the program if age is invalid
    # Calculate dog age for the first two human years
    elif h_age <= 2:
        d_age = h_age * 10.5
    # Calculate dog age for human years beyond two
    else:
        d_age = 21 + (h_age - 2) * 4
    # Return the computed dog age
    return d_age

import heapq

def larg_nnum(list1, n):
    # Retrieve the 'n' largest elements from the provided list
    largest = heapq.nlargest(n, list1)
    # Return the list of largest elements
    return largest

def check_greater(arr, number):
    # Sort the array in ascending order
    arr.sort()
    # Check if the number is greater than the largest element in the array
    if number > arr[-1]:
        # Return confirmation if the number is greater
        return ('Yes, the entered number is greater than those in the array')
    else:
        # Return a message if the number is not greater
        return ('No, entered number is less than those in the array')

def round_and_sum(list1):
    # Determine the number of elements in the list
    lenght = len(list1)
    # Round each element, sum them, and multiply by the list length
    round_and_sum = sum(list(map(round, list1)) * lenght)
    # Return the final result
    return round_and_sum

def remove_empty(tuple1):  
    # Filters out empty tuples from the input list  
    tuple1 = [t for t in tuple1 if t]  
    # Returns the filtered list without empty tuples  
    return tuple1

def check_isosceles(x, y, z):
    # Check if any two sides are equal
    if x == y or y == z or z == x:
        # If true, it's an isosceles triangle
        return True
    else:
        # If false, it's not an isosceles triangle
        return False


if __name__ == "__main__":
    pass
