from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import sys
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline


def split_at_uppercase(input_string: str) -> list:
    """
    Splits a string at uppercase letters and returns a list of the resulting substrings.

    Parameters:
    input_string (str): The string to be split.

    Returns:
    list: A list of substrings obtained by splitting the input string at uppercase letters.
    """
    # Initialize an empty list to store the resulting substrings
    substrings = []
    # Initialize a variable to keep track of the start index of the current substring
    start = 0

    # Iterate through the string to find uppercase letters
    for i, char in enumerate(input_string):
        if char.isupper() and i != start:  # Check if the character is uppercase and not the first character
            # Append the substring from start to the current index (excluding the uppercase character)
            substrings.append(input_string[start:i])
            # Update the start index to the current position
            start = i

    # Append the last substring (from the last start index to the end of the string)
    substrings.append(input_string[start:])

    return substrings


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_strings = [
        "HelloWorld",  # Normal case
        "SplitAtUpperCase",  # Multiple uppercase letters
        "noUppercaseHere",  # Only one uppercase letter
        "ALLUPPERCASE",  # All uppercase letters
        "",  # Empty string
        "single",  # No uppercase letters
        "CamelCaseExample"  # Mixed case
    ]

    for test in test_strings:
        result = split_at_uppercase(test)
        print(f"Input: '{test}'")
        print(f"Output: {result}")
        print("---")

def separate_numbers_and_positions(input_string: str) -> None:
    """
    Separates and prints the numbers and their positions in a given string.

    Parameters:
    input_string (str): The input string to process.

    Returns:
    None: Prints the numbers and their positions directly.
    """
    # Iterate through each character in the string along with its index
    for index, char in enumerate(input_string):
        # Check if the character is a digit
        if char.isdigit():
            # Print the number and its position (index)
            print(f"Number: {char}, Position: {index}")

# Example usage
if __name__ == "__main__":
    # Test cases
    test_strings = [
        "abc123",          # Normal case
        "hello456world",   # Numbers in the middle
        "789",             # Only numbers
        "no_numbers_here", # No numbers
        "",                # Empty string
        "1a2b3c4d",        # Mixed numbers and letters
    ]

    for test in test_strings:
        print(f"Input: '{test}'")
        separate_numbers_and_positions(test)
        print("---")

def is_lucid(num):
    """
    Check if a number is a lucid number (no repeated digits).
    
    Args:
        num (int): The number to check.
        
    Returns:
        bool: True if the number is lucid, False otherwise.
    """
    # Convert the number to a string to easily access digits
    num_str = str(num)
    # Create a set to track seen digits
    seen_digits = set()
    
    # Iterate through each digit in the string representation of the number
    for digit in num_str:
        # If the digit is already in the seen set, it's not lucid
        if digit in seen_digits:
            return False
        # Add the digit to the seen set
        seen_digits.add(digit)
    
    # If no digits were repeated, it's a lucid number
    return True

def largest_lucid_number(n):
    """
    Find the largest lucid number smaller than or equal to n.
    
    Args:
        n (int): The upper limit to search for a lucid number.
        
    Returns:
        int: The largest lucid number less than or equal to n; 
             returns -1 if no such number exists.
    """
    # Start checking from n downwards
    for num in range(n, -1, -1):
        if is_lucid(num):
            return num  # Return the first lucid number found
    
    # If no lucid number is found (should not happen for n >= 0)
    return -1

def main():
    n = 1234  # Example input
    result = largest_lucid_number(n)
    print(f"The largest lucid number less than or equal to {n} is: {result}")
    
if __name__ == "__main__":
    main()

def sum_of_factors(n):
    """
    Function to find the minimum sum of factors of a given number n.

    Parameters:
    n (int): The number for which we want to find the sum of factors.

    Returns:
    int: The sum of factors of n, or 0 if n is less than 1.
    """
    # Edge case: if n is less than 1, return 0
    if n < 1:
        return 0

    sum_factors = 0
    # Iterate from 1 to the square root of n to find factors
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:  # If i is a factor
            sum_factors += i  # Add the factor i
            if i != n // i:  # Avoid adding the square root twice
                sum_factors += n // i  # Add the complementary factor

    return sum_factors


def main():
    # Example usage of the sum_of_factors function
    number = 12
    result = sum_of_factors(number)
    print(f"The sum of factors of {number} is: {result}")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
