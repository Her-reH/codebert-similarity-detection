import sys
from sklearn.neighbors import KNeighborsClassifier
import joblib
import json
from sklearn.preprocessing import StandardScaler
from pathlib import Path
import random
from sklearn.model_selection import train_test_split
import os
from sklearn.ensemble import RandomForestClassifier


def binomial_coeffi(n, k):
    # Base case: if k is 0 or equal to n, return 1
    if (k == 0 or k == n):
        return 1
    # Recursive case: compute binomial coefficient using Pascal's identity
    return (binomial_coeffi(n - 1, k - 1) 
            + binomial_coeffi(n - 1, k))

def rencontres_number(n, m):
    # Base case: if both n and m are 0, return 1
    if (n == 0 and m == 0):
        return 1
    # Base case: if n is 1 and m is 0, return 0
    if (n == 1 and m == 0):
        return 0
    # Base case: if m is 0, compute rencontres number recursively
    if (m == 0):
        return ((n - 1) * (rencontres_number(n - 1, 0) 
                + rencontres_number(n - 2, 0)))
    # General case: compute rencontres number using binomial coefficient
    return (binomial_coeffi(n, m) * rencontres_number(n - m, 0))

def set_to_tuple(s):
    # Convert the set into a sorted tuple
    t = tuple(sorted(s))
    # Return the sorted tuple
    return (t)

import math as mt

def get_Position(a, n, m):
    # Adjust each element in the array based on the divisor m
    for i in range(n):
        a[i] = (a[i] // m + (a[i] % m != 0))  
    
    # Initialize variables to track the maximum value and its position
    result, maxx = -1, -1
    
    # Iterate through the array in reverse to find the last occurrence of the maximum value
    for i in range(n - 1, -1, -1): 
        if (maxx < a[i]): 
            maxx = a[i] 
            result = i 
    
    # Return the position (1-based index) of the maximum value
    return result + 1

def set_left_most_unset_bit(n):
    # Check if all bits are set; if so, return n as is
    if not (n & (n + 1)):
        return n
    # Initialize variables to track position and count
    pos, temp, count = 0, n, 0
    # Iterate through the bits of n
    while temp:
        # Update the position of the leftmost unset bit
        if not (temp & 1):
            pos = count
        count += 1
        temp >>= 1
    # Set the leftmost unset bit and return the result
    return (n | (1 << (pos)))

import math

def divSum(n):
    # Initialize the sum with 1 since 1 is a divisor of every number
    sum = 1
    # Start checking divisors from 2
    i = 2
    # Loop through potential divisors up to the square root of n
    while(i * i <= n):
        # If i is a divisor of n, add both i and n/i to the sum
        if (n % i == 0):
            sum = (sum + i + math.floor(n / i))
        # Move to the next potential divisor
        i += 1
    # Return the total sum of divisors
    return sum

def areEquivalent(num1, num2):
    # Check if the sum of divisors of num1 equals that of num2
    return divSum(num1) == divSum(num2)

def first_Repeated_Char(str):
    # Create an empty dictionary to track characters
    h = {}
    # Iterate through each character in the string
    for ch in str:
        # Check if the character is already in the dictionary
        if ch in h:
            # If found, return the repeated character
            return ch
        else:
            # If not found, add the character to the dictionary
            h[ch] = 0
    # If no repeated character is found, return null character
    return '\0'


if __name__ == "__main__":
    pass
