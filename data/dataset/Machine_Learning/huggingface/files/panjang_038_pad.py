from pathlib import Path
import sys
from sklearn.model_selection import train_test_split
import os
import joblib
import numpy as np
from collections import Counter
import math
import json


def chinese_zodiac(year):
    zodiac_signs = [
        'Dragon', 'Snake', 'Horse', 'sheep', 'Monkey', 
        'Rooster', 'Dog', 'Pig', 'Rat', 'Ox', 'Tiger', 'Hare'
    ]
    index = (year - 2000) % 12
    return zodiac_signs[index]

def divide_lists(list1, list2):
    result = []
    for i in range(len(list1)):
        result.append(list1[i] / list2[i])
    return result

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left_child = None
        self.right_child = None

def calculate_height(node):
    if not node:
        return 0
    left_height = calculate_height(node.left_child)
    right_height = calculate_height(node.right_child)
    return max(left_height, right_height) + 1

def check_balance(node):
    if node is None:
        return True
    left_height = calculate_height(node.left_child)
    right_height = calculate_height(node.right_child)
    if abs(left_height - right_height) > 1:
        return False
    return check_balance(node.left_child) and check_balance(node.right_child)

def radix_sort(arr):
    BASE = 10
    digit_place = 1
    largest_num = max(arr)

    while digit_place <= largest_num:
        buckets = [[] for _ in range(BASE)]
        for number in arr:
            digit = (number // digit_place) % BASE
            buckets[digit].append(number)
        index = 0
        for bucket in buckets:
            for num in bucket:
                arr[index] = num
                index += 1
        digit_place *= BASE
    return arr

def max_gold(grid):
    """
    Solve the Gold Mine Problem using Dynamic Programming.

    Parameters:
    grid (list of list of int): 2D grid representing the gold mine.

    Returns:
    int: Maximum amount of gold that can be collected.
    """
    # Handle edge case: empty grid
    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    # Create a DP table to store intermediate results
    dp = [[0] * cols for _ in range(rows)]

    # Initialize the last column of the DP table
    for i in range(rows):
        dp[i][cols - 1] = grid[i][cols - 1]

    # Fill the DP table column by column, from the second last to the first
    for j in range(cols - 2, -1, -1):  # Start from the second last column
        for i in range(rows):
            # Initialize the maximum gold that can be collected from (i, j)
            max_gold_collected = grid[i][j]

            # Check the three possible moves: right, right-up, right-down
            if i > 0:  # Move right-up
                max_gold_collected = max(max_gold_collected, grid[i][j] + dp[i - 1][j + 1])
            if i < rows - 1:  # Move right-down
                max_gold_collected = max(max_gold_collected, grid[i][j] + dp[i + 1][j + 1])
            # Move right
            max_gold_collected = max(max_gold_collected, grid[i][j] + dp[i][j + 1])

            # Update the DP table
            dp[i][j] = max_gold_collected

    # The answer is the maximum value in the first column of the DP table
    return max(dp[i][0] for i in range(rows))


# Test Cases
if __name__ == "__main__":
    # Example 1
    grid1 = [
        [1, 3, 3],
        [2, 1, 4],
        [0, 6, 4]
    ]
    print("Max Gold (Example 1):", max_gold(grid1))  # Expected: 12

    # Example 2
    grid2 = [
        [1, 3, 1, 5],
        [2, 2, 4, 1],
        [5, 0, 2, 3],
        [0, 6, 1, 2]
    ]
    print("Max Gold (Example 2):", max_gold(grid2))  # Expected: 16

    # Edge Case: Empty grid
    grid3 = []
    print("Max Gold (Empty Grid):", max_gold(grid3))  # Expected: 0

    # Edge Case: Single row
    grid4 = [
        [1, 2, 3, 4]
    ]
    print("Max Gold (Single Row):", max_gold(grid4))  # Expected: 10

    # Edge Case: Single column
    grid5 = [
        [1],
        [2],
        [3]
    ]
    print("Max Gold (Single Column):", max_gold(grid5))  # Expected: 3


if __name__ == "__main__":
    pass
