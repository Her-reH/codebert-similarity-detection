from sklearn.neighbors import KNeighborsClassifier
from collections import Counter
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import os
import json
from sklearn.model_selection import train_test_split
import random


def return_sum(dict):
    # Initialize a variable to store the total sum
    sum = 0
    # Iterate through the values in the dictionary
    for i in dict.values():
        # Add each value to the sum
        sum = sum + i
    # Return the final sum
    return sum

from collections import Counter

def count_variable(a, b, c, d):
    # Create a Counter object with the provided variables
    c = Counter(p=a, q=b, r=c, s=d)
    # Return a list of elements from the Counter
    return list(c.elements())

def test_duplicate(arraynums):
    # Create a set from the input array to remove duplicates
    nums_set = set(arraynums)    
    # Compare lengths to determine if duplicates exist
    return len(arraynums) != len(nums_set)

def big_diff(nums):
    # Compute the difference between the largest and smallest numbers in the list
    diff = max(nums) - min(nums)
    # Return the calculated difference
    return diff

def max_difference(test_list):
    # Compute the absolute differences between pairs in the list
    temp = [abs(b - a) for a, b in test_list]
    # Find the maximum difference
    res = max(temp)
    # Return the result
    return (res)

def get_Pairs_Count(arr, n, sum):
    # Initialize a counter to keep track of valid pairs
    count = 0  
    
    # Iterate through the array to find pairs
    for i in range(0, n):
        # Check all elements after the current one
        for j in range(i + 1, n):
            # If the sum of the pair matches the target, increment the counter
            if arr[i] + arr[j] == sum:
                count += 1
    
    # Return the total count of valid pairs
    return count

def multiple_to_single(L):
    # Convert the list of numbers into a single integer
    x = int("".join(map(str, L)))
    # Return the resulting integer
    return x

def remove_kth_element(list1, L):
    # This function removes the element at the L-th position from list1
    # It combines the elements before and after the L-th position
    return list1[:L-1] + list1[L:]

def diameter_circle(r):
    # Compute the diameter of a circle given its radius
    diameter = 2 * r
    # Return the calculated diameter
    return diameter

def maximum(a, b):
    # Compare the two numbers and return the larger one
    if a >= b:
        # If 'a' is greater or equal, return 'a'
        return a
    else:
        # Otherwise, return 'b'
        return b

import re

def remove_char(S):
    # This function removes all non-alphanumeric characters from the string S
    result = re.sub('[\W_]+', '', S)  # Replace all non-word characters and underscores with an empty string
    return result  # Return the cleaned string

def count_unset_bits(n):
    # Initialize a counter to track unset bits
    count = 0
    # Start with the first bit position
    x = 1
    # Iterate through all bit positions up to n
    while(x < n + 1):
        # Check if the current bit is unset
        if ((x & n) == 0):
            # Increment the counter if the bit is unset
            count += 1
        # Move to the next bit position
        x = x << 1
    # Return the total count of unset bits
    return count

import re

def find_character(string):
    # Extract all uppercase letters from the input string
    uppercase_characters = re.findall(r"[A-Z]", string)
    # Extract all lowercase letters from the input string
    lowercase_characters = re.findall(r"[a-z]", string)
    # Extract all numerical digits from the input string
    numerical_characters = re.findall(r"[0-9]", string)
    # Extract all special characters (comma, period, exclamation, question mark) from the input string
    special_characters = re.findall(r"[, .!?]", string)
    # Return the extracted characters as a tuple
    return uppercase_characters, lowercase_characters, numerical_characters, special_characters

def month_season(month, days):
    # Determine the season based on the month
    if month in ('January', 'February', 'March'):
        season = 'winter'
    elif month in ('April', 'May', 'June'):
        season = 'spring'
    elif month in ('July', 'August', 'September'):
        season = 'summer'
    else:
        season = 'autumn'
    
    # Adjust the season based on specific dates
    if (month == 'March') and (days > 19):
        season = 'spring'
    elif (month == 'June') and (days > 20):
        season = 'summer'
    elif (month == 'September') and (days > 21):
        season = 'autumn'
    elif (month == 'October') and (days > 21):
        season = 'autumn'
    elif (month == 'November') and (days > 21):
        season = 'autumn'
    elif (month == 'December') and (days > 20):
        season = 'winter'
    
    # Return the final season
    return season

def harmonic_sum(n):
    # Base case: if n is less than 2, return 1
    if n < 2:
        return 1
    else:
        # Recursive case: add 1/n to the harmonic sum of n-1
        return 1 / n + (harmonic_sum(n - 1))

import re

def text_match_two_three(text):
    # Define the regex pattern to match 'a' followed by 2 or 3 'b's
    patterns = 'ab{2,3}'
    # Check if the pattern exists in the input text
    if re.search(patterns, text):
        # Return a success message if a match is found
        return 'Found a match!'
    else:
        # Return a failure message if no match is found
        return 'Not matched!'

def add_K_element(test_list, K):
    # Compute a new list where K is added to each element in every tuple
    res = [tuple(j + K for j in sub) for sub in test_list]
    # Return the resulting list
    return res

def tetrahedral_number(n):
    # Computes the nth tetrahedral number using the formula (n * (n + 1) * (n + 2)) / 6
    return (n * (n + 1) * (n + 2)) / 6


if __name__ == "__main__":
    pass
