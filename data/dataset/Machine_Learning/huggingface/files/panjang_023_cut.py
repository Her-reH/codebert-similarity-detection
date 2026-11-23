from sklearn.pipeline import Pipeline
import os
import pandas as pd
import sys
import math
from sklearn.neighbors import KNeighborsClassifier
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from pathlib import Path


def perfect_squares(a, b):
    # Initialize an empty list to store perfect squares
    lists = []
    # Iterate through the range from a to b (inclusive)
    for i in range(a, b + 1):
        j = 1
        # Check if j squared is less than or equal to i
        while j * j <= i:
            # If j squared equals i, it's a perfect square
            if j * j == i:
                lists.append(i)
            # Increment j to check the next number
            j = j + 1
        # Increment i to move to the next number in the range
        i = i + 1
    # Return the list of perfect squares
    return lists

def compute_Last_Digit(A, B):
    # Initialize the result variable to 1
    variable = 1
    # If A and B are equal, return 1
    if A == B:
        return 1
    # If the difference between B and A is 5 or more, return 0
    elif (B - A) >= 5:
        return 0
    else:
        # Iterate through the range from A+1 to B+1
        for i in range(A + 1, B + 1):
            # Update the result by multiplying with the last digit of i
            variable = (variable * (i % 10)) % 10
        # Return the last digit of the result
        return variable % 10

def decimal_to_Octal(deciNum):
    octalNum = 0  # Initialize the octal number
    countval = 1  # Place value for octal digits
    dNo = deciNum  # Store the original decimal number
    while (deciNum != 0):  # Loop until the decimal number is reduced to 0
        remainder = deciNum % 8  # Get the remainder when divided by 8
        octalNum += remainder * countval  # Build the octal number
        countval = countval * 10  # Update the place value
        deciNum //= 8  # Reduce the decimal number by dividing by 8
    return (octalNum)  # Return the final octal number

def string_to_list(string):
    # Convert the input string into a list by splitting it at spaces
    lst = list(string.split(" "))
    # Return the resulting list
    return lst

def Check_Solution(a, b, c):
    # Verify if the equation 2*b^2 equals 9*a*c holds true
    if (2 * b * b == 9 * a * c):
        # Return "Yes" if the condition is satisfied
        return "Yes"
    else:
        # Return "No" if the condition is not met
        return "No"

def max_Product(arr):
    # Determine the length of the input array
    arr_len = len(arr)
    # If the array has fewer than 2 elements, return a message
    if (arr_len < 2):
        return ("No pairs exists")
    # Initialize two variables to store the first two elements
    x = arr[0]; y = arr[1]
    # Iterate through the array to find the pair with the maximum product
    for i in range(0, arr_len):
        for j in range(i + 1, arr_len):
            # Check if the current pair's product is greater than the stored pair
            if (arr[i] * arr[j] > x * y):
                x = arr[i]; y = arr[j]
    # Return the pair with the maximum product
    return x, y

def armstrong_number(number):
    # Initialize sum and counter
    sum = 0
    times = 0
    temp = number

    # Count the number of digits in the number
    while temp > 0:
        times = times + 1
        temp = temp // 10

    # Reset temp to the original number
    temp = number

    # Calculate the sum of digits raised to the power of the number of digits
    while temp > 0:
        reminder = temp % 10
        sum = sum + (reminder ** times)
        temp //= 10

    # Check if the number is an Armstrong number
    if number == sum:
        return True
    else:
        return False

def parabola_directrix(a, b, c):
    # Compute the directrix of a parabola given coefficients a, b, and c
    directrix = ((int)(c - ((b * b) + 1) * 4 * a))
    # Return the calculated directrix value
    return directrix


if __name__ == "__main__":
    pass
