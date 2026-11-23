from sklearn.pipeline import Pipeline
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
import math
from collections import Counter
from sklearn.ensemble import RandomForestClassifier
import random


def len_log(list1):
    # Initialize the minimum length with the length of the first element
    min = len(list1[0])
    # Iterate through each element in the list
    for i in list1:
        # Check if the current element's length is less than the minimum
        if len(i) < min:
            # Update the minimum length
            min = len(i)
    # Return the smallest length found
    return min

def count_Squares(m, n):
    # Ensure m is the smaller number for the formula to work correctly
    if (n < m):
        temp = m
        m = n
        n = temp
    # Calculate the total number of squares in an m x n grid
    return n * (n + 1) * (3 * m - n + 1) // 6

import math

def surfacearea_cone(r, h):
    # Calculate the slant height of the cone using the Pythagorean theorem
    l = math.sqrt(r * r + h * h)
    
    # Compute the surface area of the cone using the formula πr(r + l)
    SA = math.pi * r * (r + l)
    
    # Return the calculated surface area
    return SA

def add_nested_tuples(test_tup1, test_tup2):
    # Combine corresponding elements of nested tuples
    res = tuple(tuple(a + b for a, b in zip(tup1, tup2))
                for tup1, tup2 in zip(test_tup1, test_tup2))
    # Return the resulting tuple
    return res

def sum_difference(n):
    # Initialize variables to store the sum of squares and the square of the sum
    sumofsquares = 0
    squareofsum = 0
    
    # Iterate through numbers from 1 to n
    for num in range(1, n+1):
        # Calculate the sum of squares
        sumofsquares += num * num
        # Calculate the sum of numbers
        squareofsum += num
    
    # Square the sum of numbers
    squareofsum = squareofsum ** 2
    
    # Return the difference between the square of the sum and the sum of squares
    return squareofsum - sumofsquares

import math

def area_pentagon(a):
    # Computes the area of a regular pentagon with side length 'a'.
    # Formula: (sqrt(5*(5 + 2*sqrt(5))) * a^2) / 4
    area = (math.sqrt(5 * (5 + 2 * math.sqrt(5))) * pow(a, 2)) / 4.0
    # Returns the calculated area.
    return area

def sort_sublists(list1):
    # Sort each sublist within the main list
    result = list(map(sorted, list1))
    # Return the list with sorted sublists
    return result

def count_alpha_dig_spl(string):
    # Initialize counters for alphabets, digits, and special characters
    alphabets = digits = special = 0
    # Iterate through each character in the string
    for i in range(len(string)):
        # Check if the character is an alphabet
        if string[i].isalpha():
            alphabets += 1
        # Check if the character is a digit
        elif string[i].isdigit():
            digits += 1
        # Otherwise, it's a special character
        else:
            special += 1
    # Return the counts of alphabets, digits, and special characters
    return (alphabets, digits, special)

def same_order(l1, l2):
    # Find elements that are present in both lists
    common_elements = set(l1) & set(l2)
    # Filter l1 to keep only the common elements
    l1 = [e for e in l1 if e in common_elements]
    # Filter l2 to keep only the common elements
    l2 = [e for e in l2 if e in common_elements]
    # Check if the filtered lists are identical
    return l1 == l2

def sorted_dict(dict1):
    # Create a new dictionary where each value is sorted
    sorted_dict = {x: sorted(y) for x, y in dict1.items()}
    # Return the newly sorted dictionary
    return sorted_dict

def min_length_list(input_list):
    # Determine the smallest length among all elements in the list
    min_length = min(len(x) for x in input_list)  
    # Find the element with the smallest length
    min_list = min(input_list, key=lambda i: len(i))
    # Return both the smallest length and the corresponding element
    return (min_length, min_list)

M = 100

def maxAverageOfPath(cost, N):
    # Initialize a 2D array to store cumulative path costs
    dp = [[0 for i in range(N + 1)] for j in range(N + 1)]
    # Set the starting point to the first element in the cost matrix
    dp[0][0] = cost[0][0]
    
    # Calculate cumulative costs for the first column
    for i in range(1, N):
        dp[i][0] = dp[i - 1][0] + cost[i][0]
    
    # Calculate cumulative costs for the first row
    for j in range(1, N):
        dp[0][j] = dp[0][j - 1] + cost[0][j]
    
    # Fill the rest of the dp table by choosing the maximum path
    for i in range(1, N):
        for j in range(1, N):
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]) + cost[i][j]
    
    # Return the average of the maximum path cost
    return dp[N - 1][N - 1] / (2 * N - 1)


if __name__ == "__main__":
    pass
