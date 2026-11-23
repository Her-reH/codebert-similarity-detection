import os
import math
import sys
from collections import Counter
import json
import joblib
from pathlib import Path
import numpy as np
from sklearn.model_selection import train_test_split


def chinese_zodiac(year):
    # Determine the Chinese zodiac sign based on the given year
    if (year - 2000) % 12 == 0:
        sign = 'Dragon'  # Year corresponds to the Dragon
    elif (year - 2000) % 12 == 1:
        sign = 'Snake'  # Year corresponds to the Snake
    elif (year - 2000) % 12 == 2:
        sign = 'Horse'  # Year corresponds to the Horse
    elif (year - 2000) % 12 == 3:
        sign = 'sheep'  # Year corresponds to the Sheep
    elif (year - 2000) % 12 == 4:
        sign = 'Monkey'  # Year corresponds to the Monkey
    elif (year - 2000) % 12 == 5:
        sign = 'Rooster'  # Year corresponds to the Rooster
    elif (year - 2000) % 12 == 6:
        sign = 'Dog'  # Year corresponds to the Dog
    elif (year - 2000) % 12 == 7:
        sign = 'Pig'  # Year corresponds to the Pig
    elif (year - 2000) % 12 == 8:
        sign = 'Rat'  # Year corresponds to the Rat
    elif (year - 2000) % 12 == 9:
        sign = 'Ox'  # Year corresponds to the Ox
    elif (year - 2000) % 12 == 10:
        sign = 'Tiger'  # Year corresponds to the Tiger
    else:
        sign = 'Hare'  # Year corresponds to the Hare
    return sign  # Return the determined zodiac sign

def div_list(nums1, nums2):
    # Compute the element-wise division of two lists
    result = map(lambda x, y: x / y, nums1, nums2)
    # Convert the map object to a list and return it
    return list(result)

class Node:
    # Constructor to initialize a node with data
    def __init__(self, data):
        self.data = data  # Node's data
        self.left = None  # Left child
        self.right = None  # Right child

# Function to calculate the height of a binary tree
def get_height(root):
    if root is None:  # Base case: empty tree has height 0
        return 0
    # Recursively compute the height of left and right subtrees
    return max(get_height(root.left), get_height(root.right)) + 1

# Function to check if a binary tree is balanced
def is_tree_balanced(root):
    if root is None:  # Base case: empty tree is balanced
        return True
    # Calculate heights of left and right subtrees
    lh = get_height(root.left)
    rh = get_height(root.right)
    # Check if the tree is balanced and both subtrees are balanced
    if (abs(lh - rh) <= 1) and is_tree_balanced(root.left) and is_tree_balanced(root.right):
        return True
    return False


if __name__ == "__main__":
    pass
