import joblib
from sklearn.ensemble import RandomForestClassifier
from collections import Counter
import math
from sklearn.pipeline import Pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
import random


def len_log(list1):
    min_length = len(list1[0])
    for item in list1:
        current_length = len(item)
        if current_length < min_length:
            min_length = current_length
    return min_length

def count_Squares(m, n):
    # Swap m and n if n is smaller than m
    if n < m:
        m, n = n, m  # Swapping in a single line
    
    # Calculate the number of squares using the formula
    squares = n * (n + 1) * (3 * m - n + 1) // 6
    
    return squares

import math

def surfacearea_cone(r, h):
    # Calculate the slant height
    slant_height = math.sqrt(r * r + h * h)
    
    # Calculate the surface area
    surface_area = math.pi * r * (r + slant_height)
    
    return surface_area

def add_nested_tuples(test_tup1, test_tup2):
    # Initialize an empty list to store the result
    result = []

    # Iterate through the pairs of tuples from test_tup1 and test_tup2
    for tup1, tup2 in zip(test_tup1, test_tup2):
        # Create a new tuple by adding corresponding elements from tup1 and tup2
        summed_tuple = tuple(a + b for a, b in zip(tup1, tup2))
        # Append the summed tuple to the result list
        result.append(summed_tuple)

    # Convert the result list to a tuple and return it
    return tuple(result)

def sum_difference(n):
    squareofsum = 0
    sumofsquares = 0
    
    for num in range(1, n+1):
        squareofsum += num
        sumofsquares += num * num
    
    squareofsum = squareofsum ** 2
    return squareofsum - sumofsquares

import math

def area_pentagon(side_length):
    # Calculate the area of a regular pentagon
    numerator = math.sqrt(5 * (5 + 2 * math.sqrt(5))) * math.pow(side_length, 2)
    area = numerator / 4.0
    return area

def sort_sublists(list1):
    sorted_sublists = []
    for sublist in list1:
        sorted_sublists.append(sorted(sublist))
    return sorted_sublists

def count_alpha_dig_spl(string):
    alphabets = digits = special = 0
    for char in string:
        if char.isdigit():
            digits += 1
        elif char.isalpha():
            alphabets += 1
        else:
            special += 1
    return (alphabets, digits, special)

def same_order(l1, l2):
    # Find common elements between the two lists
    common_elements = set(l1).intersection(set(l2))
    
    # Filter both lists to retain only common elements
    filtered_l1 = [e for e in l1 if e in common_elements]
    filtered_l2 = [e for e in l2 if e in common_elements]
    
    # Compare the filtered lists to check if they are in the same order
    return filtered_l1 == filtered_l2

def sorted_dict(dict1):
    result = {}
    for key, value in dict1.items():
        sorted_values = sorted(value)
        result[key] = sorted_values
    return result

def min_length_list(input_list):
    # Find the minimum length in the list
    min_list = min(input_list, key=lambda i: len(i))
    # Calculate the minimum length of the elements
    min_length = len(min_list)
    # Return the results
    return min_length, min_list

M = 100

def maxAverageOfPath(cost, N):
    dp = [[0 for j in range(N + 1)] for i in range(N + 1)]
    dp[0][0] = cost[0][0]

    for j in range(1, N):
        dp[0][j] = dp[0][j - 1] + cost[0][j]

    for i in range(1, N):
        dp[i][0] = dp[i - 1][0] + cost[i][0]

    for j in range(1, N):
        for i in range(1, N):
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]) + cost[i][j]

    return dp[N - 1][N - 1] / (2 * N - 1)

def select_nth_items(lst: list, n: int) -> list:
    """
    Selects every nth item from a given list.

    Parameters:
    lst (list): The input list from which to select items.
    n (int): The interval at which to select items (e.g., 2 for every second item).

    Returns:
    list: A new list containing every nth item from the input list.

    Raises:
    ValueError: If n is less than or equal to 0.
    """
    # Handle invalid input for n
    if n <= 0:
        raise ValueError("n must be a positive integer greater than 0.")

    # Use list slicing to select every nth item
    # Start at index n-1 (0-based indexing) and step by n
    return lst[n - 1::n]

# Example usage
if __name__ == "__main__":
    # Test cases
    test_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    test_n_values = [1, 2, 3, 4, 5]

    for n in test_n_values:
        try:
            result = select_nth_items(test_list, n)
            print(f"Input list: {test_list}")
            print(f"Selecting every {n}th item: {result}")
            print("---")
        except ValueError as e:
            print(f"Error: {e}")

def string_to_tuple(input_string: str) -> tuple:
    """
    Convert a given string into a tuple of its characters.

    Parameters:
    input_string (str): The string to be converted into a tuple.

    Returns:
    tuple: A tuple containing each character of the input string.
    """
    # Handle edge case: if the input is not a string, raise a TypeError
    if not isinstance(input_string, str):
        raise TypeError("Input must be a string.")

    # Convert the string to a tuple using tuple() constructor
    return tuple(input_string)

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        "hello",        # Normal string
        "",             # Empty string
        "12345",        # String with numbers
        " ",            # String with a single space
        "a",            # Single character
        123,            # Non-string input (should raise TypeError)
    ]

    for test in test_cases:
        try:
            result = string_to_tuple(test)
            print(f"Input: {repr(test)}")
            print(f"Output: {result}")
        except TypeError as e:
            print(f"Input: {repr(test)}")
            print(f"Error: {e}")
        print("---")

def power_of_index(bases: list) -> list:
    """
    Create a list where each element is a base raised to the power of its index.

    Parameters:
    bases (list): A list of base numbers.

    Returns:
    list: A list containing the power of each base raised to its corresponding index.
    """
    # Use map to apply a lambda function to each base and its index
    # The lambda function calculates base^index
    result = list(map(lambda base_index: base_index[0] ** base_index[1], enumerate(bases)))
    return result

# Example usage
if __name__ == "__main__":
    test_cases = [
        [2, 3, 4],  # Normal case
        [],         # Empty list
        [5],        # Single element
        [0, 1, 2],  # Includes zero
        [-1, -2, -3]  # Negative bases
    ]

    for test in test_cases:
        print(f"Input: {test}")
        print(f"Output: {power_of_index(test)}")
        print("---")


if __name__ == "__main__":
    pass
