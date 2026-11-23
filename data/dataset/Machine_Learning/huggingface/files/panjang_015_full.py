from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import random
from pathlib import Path
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from collections import Counter


def binomial_coeff(n, k): 
    # Create a 2D list to store binomial coefficients
    C = [[0 for j in range(k + 1)] 
            for i in range(n + 1)] 
    # Fill the 2D list using dynamic programming
    for i in range(0, n + 1): 
        for j in range(0, min(i, k) + 1): 
            # Base cases: when j is 0 or j equals i
            if (j == 0 or j == i): 
                C[i][j] = 1
            else: 
                # Recurrence relation for binomial coefficients
                C[i][j] = (C[i - 1][j - 1] 
                            + C[i - 1][j]) 
    # Return the binomial coefficient C(n, k)
    return C[n][k] 

def lobb_num(n, m): 
    # Calculate the Lobb number using the binomial coefficient
    return (((2 * m + 1) *
        binomial_coeff(2 * n, m + n)) 
                    / (m + n + 1))

from array import array

def zero_count(nums):
    # Determine the total number of elements in the array
    total_elements = len(nums)
    # Initialize a counter for zero elements
    zero_counter = 0
    # Iterate through each element in the array
    for num in nums:
        # Check if the current element is zero
        if num == 0:
            # Increment the zero counter
            zero_counter += 1
        else:
            # Do nothing if the element is not zero
            pass
    # Calculate and return the proportion of zeros, rounded to 2 decimal places
    return round(zero_counter / total_elements, 2)

def check_monthnumber(monthname3):
    # Check if the month has 30 days
    if monthname3 == "April" or monthname3 == "June" or monthname3 == "September" or monthname3 == "November":
        # Return True if the month is one of the specified months
        return True
    else:
        # Return False for all other months
        return False

def is_palindrome(n):
    # Initialize divisor to 1
    divisor = 1
    # Find the largest divisor for the number
    while (n / divisor >= 10):
        divisor *= 10
    # Check if the number is a palindrome
    while (n != 0):
        # Extract the leading digit
        leading = n // divisor
        # Extract the trailing digit
        trailing = n % 10
        # Compare leading and trailing digits
        if (leading != trailing):
            return False
        # Remove the leading and trailing digits
        n = (n % divisor) // 10
        # Reduce the divisor by a factor of 100
        divisor = divisor // 100
    # If all digits match, it's a palindrome
    return True

def largest_palindrome(A, n):
    # Sort the array in ascending order
    A.sort()
    # Iterate from the end of the array to find the largest palindrome
    for i in range(n - 1, -1, -1):
        # Check if the current element is a palindrome
        if (is_palindrome(A[i])):
            # Return the largest palindrome found
            return A[i]
    # If no palindrome is found, return -1
    return -1

def check_identical(test_list1, test_list2):
    # Compare the two lists to check if they are the same
    res = test_list1 == test_list2
    # Return the comparison result
    return (res)

def smallest_multiple(n):
    # Check if n is less than or equal to 2
    if (n <= 2):
        return n
    # Start checking from twice the value of n
    i = n * 2
    # Generate a list of factors to check
    factors = [number for number in range(n, 1, -1) if number * 2 > n]
    # Loop indefinitely until the smallest multiple is found
    while True:
        # Check divisibility for each factor
        for a in factors:
            if i % a != 0:
                # Increment i by n and restart the loop
                i += n
                break
            # If all factors divide i evenly, return i
            if (a == factors[-1] and i % a == 0):
                return i

def check_Equality(s):
    # Verify if the first and last characters of the string are identical
    return (ord(s[0]) == ord(s[len(s) - 1]));

def count_Substring_With_Equal_Ends(s):
    # Initialize the counter for substrings with matching ends
    result = 0;
    # Determine the length of the input string
    n = len(s);
    # Iterate through all possible starting positions of substrings
    for i in range(n):
        # Iterate through all possible lengths of substrings starting at position i
        for j in range(1, n - i + 1):
            # Check if the substring has equal first and last characters
            if (check_Equality(s[i:i + j])):
                # Increment the counter if the condition is met
                result += 1;
    # Return the total count of such substrings
    return result;

def word_len(s):
    # Split the input string into individual words
    words = s.split(' ')
    # Check each word for odd length
    for word in words:
        # If a word has an odd length, return True
        if len(word) % 2 != 0:
            return True
        # Otherwise, return False
        else:
            return False

def first_repeated_char(str1):
    # Iterate through each character in the string
    for index, c in enumerate(str1):
        # Check if the character has appeared before
        if str1[:index + 1].count(c) > 1:
            # Return the first repeated character
            return c
    # If no repeated character is found, return "None"
    return "None"

from sys import maxsize

def max_sub_array_sum(a, size):
    # Initialize the maximum sum to the smallest possible value
    max_so_far = -maxsize - 1
    # Track the current sum of the subarray
    max_ending_here = 0
    # Variables to store the start and end indices of the maximum subarray
    start = 0
    end = 0
    # Temporary variable to track the start of the current subarray
    s = 0

    # Iterate through the array to find the maximum subarray sum
    for i in range(0, size):
        # Add the current element to the running sum
        max_ending_here += a[i]
        # Update the maximum sum and indices if the current sum is greater
        if max_so_far < max_ending_here:
            max_so_far = max_ending_here
            start = s
            end = i
        # Reset the running sum if it becomes negative
        if max_ending_here < 0:
            max_ending_here = 0
            s = i + 1

    # Return the length of the maximum subarray
    return (end - start + 1)


if __name__ == "__main__":
    pass
