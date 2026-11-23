from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.neighbors import KNeighborsClassifier
import math
import matplotlib.pyplot as plt
import os
from collections import Counter
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib
import json
import random


import math

def calculate_wind_chill(velocity, temperature):
    """
    Calculate the wind chill index using a different formula.
    :param velocity: Wind speed in km/h
    :param temperature: Air temperature in Celsius
    :return: Wind chill index rounded to the nearest integer
    """
    # Alternative formula for wind chill calculation
    if velocity > 4.8:
        wind_chill = temperature + (0.16 * temperature + 1.3) * (velocity - 4.8)
    else:
        wind_chill = temperature
    return int(round(wind_chill, 0))

def calculate_min_swaps(array, size):
    """
    Calculate the minimum number of swaps required to group all 1's together.
    :param array: The input array containing 0's and 1's
    :param size: The size of the array
    :return: The minimum number of swaps required
    """
    # Count the total number of 1's in the array
    total_ones = sum(array)
    
    # If there are no 1's or all are 1's, no swaps are needed
    if total_ones == 0 or total_ones == size:
        return 0
    
    # Initialize variables for the sliding window approach
    max_ones_in_window = 0
    current_ones = 0
    
    # Use a sliding window of size equal to the total number of 1's
    for i in range(size):
        current_ones += array[i]
        
        # Slide the window if it exceeds the size of total_ones
        if i >= total_ones:
            current_ones -= array[i - total_ones]
        
        # Track the maximum number of 1's in any window
        if current_ones > max_ones_in_window:
            max_ones_in_window = current_ones
    
    # The minimum swaps required is the total number of 1's minus the maximum in any window
    return total_ones - max_ones_in_window

def next_greater_number(num):
    """
    Find the smallest number greater than the given number using the same digits.
    :param num: The input number
    :return: The next greater number or False if not possible
    """
    digits = list(str(num))
    n = len(digits)
    
    # Find the pivot where the sequence starts decreasing
    pivot = n - 2
    while pivot >= 0 and digits[pivot] >= digits[pivot + 1]:
        pivot -= 1
    
    if pivot == -1:
        return False  # No greater number possible
    
    # Find the smallest digit greater than the pivot
    swap = n - 1
    while digits[swap] <= digits[pivot]:
        swap -= 1
    
    # Swap the pivot and swap digits
    digits[pivot], digits[swap] = digits[swap], digits[pivot]
    
    # Sort the digits after the pivot
    digits[pivot + 1:] = sorted(digits[pivot + 1:])
    
    return int("".join(digits))

def find_super_sequence(str1, str2, len1, len2):
    """
    Find the length of the shortest common supersequence of two strings.
    :param str1: First string
    :param str2: Second string
    :param len1: Length of the first string
    :param len2: Length of the second string
    :return: Length of the shortest common supersequence
    """
    # Create a DP table to store lengths of shortest common supersequence
    dp = [[0] * (len2 + 1) for _ in range(len1 + 1)]
    
    # Fill the DP table
    for i in range(len1 + 1):
        for j in range(len2 + 1):
            if i == 0:
                dp[i][j] = j
            elif j == 0:
                dp[i][j] = i
            elif str1[i - 1] == str2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1])
    
    return dp[len1][len2]

def calculate_trapezoid_area(side_a, side_b, h):
    """
    Calculate the area of a trapezoid using a different approach.
    :param side_a: Length of the first base
    :param side_b: Length of the second base
    :param h: Height of the trapezoid
    :return: Area of the trapezoid
    """
    # Calculate the average of the two bases and multiply by height
    average_bases = (side_a + side_b) / 2
    return average_bases * h

def calculate_hamming_distance(n):
    """
    Calculate the total Hamming distance for a given number.
    :param n: The number to calculate the Hamming distance for
    :return: The total Hamming distance
    """
    total = 0
    for bit in range(1, n.bit_length() + 1):
        total += n >> bit
    return total

def is_triangle_isosceles(a, b, c):
    """
    Check if a triangle is isosceles by comparing its sides.
    :param a: First side of the triangle
    :param b: Second side of the triangle
    :param c: Third side of the triangle
    :return: True if the triangle is isosceles, False otherwise
    """
    sides = [a, b, c]
    unique_sides = set(sides)
    return len(unique_sides) == 2


if __name__ == "__main__":
    pass
