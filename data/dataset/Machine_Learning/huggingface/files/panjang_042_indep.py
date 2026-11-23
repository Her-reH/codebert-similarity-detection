from sklearn.neighbors import KNeighborsClassifier
import pandas as pd
import math
from sklearn.pipeline import Pipeline
from collections import Counter
from sklearn.preprocessing import StandardScaler
import random
from sklearn.ensemble import RandomForestClassifier
import joblib


def multiply_consecutive(numbers):
    """
    Multiplies consecutive numbers in the given list.
    
    Parameters:
    numbers (list): A list of numbers to multiply.
    
    Returns:
    list: A new list containing the products of consecutive numbers.
    """
    # Check if the list has less than 2 elements
    if len(numbers) < 2:
        return []  # If so, return an empty list as no multiplication can be performed
    
    # Initialize an empty list to store the products
    products = []
    
    # Iterate through the list up to the second last element
    for i in range(len(numbers) - 1):
        # Multiply the current number by the next number
        product = numbers[i] * numbers[i + 1]
        # Append the product to the products list
        products.append(product)
    
    return products  # Return the list of products


def main():
    # Example usage of the multiply_consecutive function
    sample_list = [2, 3, 5, 7, 11]
    result = multiply_consecutive(sample_list)
    print("Original List:", sample_list)
    print("Products of Consecutive Numbers:", result)


if __name__ == "__main__":
    main()

def calculate_loss(original_amount, current_amount):
    """
    Calculate the loss amount from the original and current amounts.

    Parameters:
    original_amount (float): The original amount before any loss.
    current_amount (float): The current amount after loss.

    Returns:
    float or None: The loss amount if there is a loss, otherwise None.
    """
    # Check if the original amount is greater than the current amount
    if current_amount < original_amount:
        # Calculate the loss
        loss_amount = original_amount - current_amount
        return loss_amount
    else:
        # No loss, return None
        return None

def main():
    # Example usage of the calculate_loss function
    original = 1500.0  # Original amount
    current = 1200.0   # Current amount

    # Calculate and print the loss amount
    loss = calculate_loss(original, current)
    if loss is not None:
        print(f"Loss amount: ${loss:.2f}")
    else:
        print("No loss incurred.")

if __name__ == "__main__":
    main()

def count_unset_bits(n: int) -> int:
    """
    Count the total number of unset bits (0s) in the binary representation of all numbers from 1 to n.

    Parameters:
    n (int): The upper limit of the range (inclusive).

    Returns:
    int: The total count of unset bits from 1 to n.
    """
    if n < 1:
        return 0  # Edge case: no numbers to process

    total_unset = 0

    # Iterate through each number from 1 to n
    for num in range(1, n + 1):
        # Convert the number to its binary representation (without '0b' prefix)
        binary = bin(num)[2:]
        # Count the number of '0's in the binary string
        total_unset += binary.count('0')

    return total_unset


# Test cases to verify the solution
if __name__ == "__main__":
    # Test case 1: Normal case
    print(count_unset_bits(5))  # Binary representations: 1 (1), 2 (10), 3 (11), 4 (100), 5 (101)
    # Expected output: 1 + 1 + 0 + 2 + 1 = 5

    # Test case 2: Edge case (n = 1)
    print(count_unset_bits(1))  # Binary representation: 1 (1)
    # Expected output: 0

    # Test case 3: Edge case (n = 0)
    print(count_unset_bits(0))  # No numbers to process
    # Expected output: 0

    # Test case 4: Larger number
    print(count_unset_bits(10))  # Binary representations: 1 (1), 2 (10), 3 (11), 4 (100), 5 (101), 6 (110), 7 (111), 8 (1000), 9 (1001), 10 (1010)
    # Expected output: 0 + 1 + 0 + 2 + 1 + 1 + 0 + 3 + 2 + 2 = 12

from collections import Counter

def find_most_common_elements(text: str, n: int = None) -> list[tuple[str, int]]:
    """
    Find the most common elements (words) and their counts in a specified text.

    Parameters:
    text (str): The input text to analyze.
    n (int, optional): The number of most common elements to return. If None, returns all elements.

    Returns:
    list[tuple[str, int]]: A list of tuples containing the most common elements and their counts,
                           sorted in descending order of frequency.
    """
    # Handle edge case: empty text
    if not text:
        return []

    # Split the text into words (assuming words are separated by whitespace)
    words = text.split()

    # Use Counter to count the frequency of each word
    word_counts = Counter(words)

    # Get the most common elements
    if n is None:
        most_common = word_counts.most_common()
    else:
        most_common = word_counts.most_common(n)

    return most_common

# Example usage
if __name__ == "__main__":
    test_text = "the quick brown fox jumps over the lazy dog the dog was not amused"
    print("Most common elements:")
    print(find_most_common_elements(test_text, 3))  # Top 3 most common words
    print("\nAll elements:")
    print(find_most_common_elements(test_text))  # All words with their counts


if __name__ == "__main__":
    pass
