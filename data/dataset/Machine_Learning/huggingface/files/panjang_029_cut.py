from sklearn.linear_model import LogisticRegression
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import json
from sklearn.neighbors import KNeighborsClassifier
import os
from sklearn.pipeline import Pipeline


def sum_of_alternates(test_tuple):
    # Initialize two sums to zero
    sum1 = 0
    sum2 = 0
    # Iterate through the tuple with index and element
    for idx, ele in enumerate(test_tuple):
        # Add to sum1 if index is odd
        if idx % 2:
            sum1 += ele
        # Add to sum2 if index is even
        else:
            sum2 += ele
    # Return the two sums as a tuple
    return ((sum1), (sum2))

def rev(num):    
    # Initialize the reversed number to 0
    rev_num = 0
    # Loop until the original number becomes 0
    while (num > 0):  
        # Build the reversed number digit by digit
        rev_num = (rev_num * 10 + num % 10) 
        # Remove the last digit from the original number
        num = num // 10  
    # Return the reversed number
    return rev_num  

def check(n):    
    # Check if twice the reversed number equals the original number plus 1
    return (2 * rev(n) == n + 1)

def int_to_roman(num):
    # List of integer values corresponding to Roman numerals
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    # List of Roman numeral symbols
    syb = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    # Initialize an empty string to store the Roman numeral
    roman_num = ''
    # Start with the first index in the lists
    i = 0
    # Continue until the number is reduced to zero
    while num > 0:
        # Append the Roman numeral symbol as many times as needed
        for _ in range(num // val[i]):
            roman_num += syb[i]
            # Subtract the corresponding value from the number
            num -= val[i]
        # Move to the next value and symbol
        i += 1
    # Return the final Roman numeral string
    return roman_num

def find_longest_repeating_subseq(str):  
    # Determine the length of the input string  
    n = len(str)  
    # Initialize a 2D DP table with zeros  
    dp = [[0 for k in range(n+1)] for l in range(n+1)]  
    # Fill the DP table using nested loops  
    for i in range(1, n+1):  
        for j in range(1, n+1):  
            # Check if characters match and indices are different  
            if (str[i-1] == str[j-1] and i != j):  
                # Update the DP table value  
                dp[i][j] = 1 + dp[i-1][j-1]  
            else:  
                # Take the maximum of the left or top cell  
                dp[i][j] = max(dp[i][j-1], dp[i-1][j])  
    # Return the result from the bottom-right cell of the DP table  
    return dp[n][n]

def neg_count(list):
    # Initialize a counter for negative numbers
    neg_count = 0
    # Iterate through each number in the list
    for num in list:
        # Check if the number is less than or equal to zero
        if num <= 0:
            # Increment the counter if the condition is met
            neg_count += 1
    # Return the total count of negative numbers
    return neg_count

def count_no(A, N, L, R):
    # Initialize a counter to keep track of numbers
    count = 0
    # Iterate through the range from L to R (inclusive)
    for i in range(L, R + 1):
        # Check if the current number is not divisible by A
        if (i % A != 0):
            # Increment the counter
            count += 1
        # If the counter reaches N, stop the loop
        if (count == N):
            break
    # Return the last number checked
    return i


if __name__ == "__main__":
    pass
