from sklearn.ensemble import RandomForestClassifier
import joblib
import os
import math
from collections import Counter
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
import json
import random


def count_ways_to_paint_fence(n, k):
    # Edge case: If there are no posts, there are no ways to paint.
    if n == 0:
        return 0
    # If there is only one post, we can paint it in any of the k colors.
    if n == 1:
        return k
    # If there are two posts, we can paint each in k colors independently.
    if n == 2:
        return k * k
    
    # Initialize dp array to store the number of ways to paint i posts.
    dp = [0] * (n + 1)
    dp[1] = k  # Base case for one post
    dp[2] = k * k  # Base case for two posts

    # Populate the dp array using the recurrence relation.
    for i in range(3, n + 1):
        dp[i] = (dp[i - 1] + dp[i - 2]) * (k - 1)
    
    return dp[n]

def main():
    n = 5  # Number of posts
    k = 3  # Number of colors
    print(f"The number of ways to paint the fence with {n} posts and {k} colors is: {count_ways_to_paint_fence(n, k)}")
    
if __name__ == "__main__":
    main()

import math

def largest_inscribed_triangle_area(radius):
    """
    Calculate the area of the largest triangle that can be inscribed in a semicircle.
    
    Parameters:
    radius (float): The radius of the semicircle
    
    Returns:
    float: The area of the largest inscribed triangle
    """
    
    # The base of the triangle is the diameter of the semicircle
    base = 2 * radius
    
    # The height of the triangle is the radius of the semicircle
    height = radius
    
    # Area of the triangle = 0.5 * base * height
    area = 0.5 * base * height
    
    return area

def main():
    radius = 5  # Example radius of the semicircle
    area = largest_inscribed_triangle_area(radius)
    print(f"The area of the largest triangle inscribed in a semicircle with radius {radius} is: {area}")

if __name__ == "__main__":
    main()

def calculate_jumps(d: float, jump_length: float) -> int | None:
    """
    Calculate the number of jumps required to reach the point (d, 0) from the origin (0, 0).

    Parameters:
    d (float): The distance to the destination point on the x-axis.
    jump_length (float): The length of each jump.

    Returns:
    int | None: The minimum number of jumps required, or None if it's impossible.
    """
    # Handle edge cases
    if d == 0:
        return 0  # Already at the origin
    if jump_length <= 0:
        return None  # Invalid jump length
    if d < 0:
        d = abs(d)  # Distance is always positive

    # Check if d is divisible by jump_length
    if d % jump_length == 0:
        return int(d // jump_length)
    else:
        return None  # Impossible to reach the exact point

# Example usage
if __name__ == "__main__":
    test_cases = [
        (10, 2),  # 5 jumps
        (15, 3),  # 5 jumps
        (10, 3),  # Impossible
        (0, 5),   # 0 jumps
        (-10, 2), # 5 jumps (distance is absolute)
        (10, 0),  # Invalid
    ]

    for d, jump_length in test_cases:
        result = calculate_jumps(d, jump_length)
        print(f"Distance: {d}, Jump Length: {jump_length}")
        print(f"Jumps Required: {result}")
        print("---")

from typing import Tuple, List, Any

def copy_from_singleton_tuple(singleton: Tuple[Any]) -> List[Any]:
    """
    Convert a singleton tuple into a list containing its single element.

    Parameters:
    singleton (Tuple[Any]): A tuple expected to contain exactly one element.

    Returns:
    List[Any]: A list containing the element of the input tuple.

    Raises:
    ValueError: If the input is not a singleton tuple.
    """
    
    # Check if the input is a tuple
    if not isinstance(singleton, tuple):
        raise ValueError("Input must be a tuple.")
    
    # Check if the tuple has exactly one element
    if len(singleton) != 1:
        raise ValueError("Input must be a singleton tuple (i.e., a tuple with exactly one element).")

    # Convert the singleton tuple to a list
    return list(singleton)

def main():
    # Example usage of the function
    singleton_tuple = (42,)  # Example of a singleton tuple
    result = copy_from_singleton_tuple(singleton_tuple)
    print(result)  # Output: [42]

    # Uncomment below to see error handling
    # invalid_tuple = (1, 2)  # This will raise an error
    # print(copy_from_singleton_tuple(invalid_tuple))

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
