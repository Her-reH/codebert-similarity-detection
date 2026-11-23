def count_lowercase_letters(input_string: str) -> int:
    """
    Count the number of lowercase letters in a given string.

    Parameters:
    input_string (str): The string to analyze.

    Returns:
    int: The count of lowercase letters in the string.
    """
    # Initialize a counter for lowercase letters
    lowercase_count = 0

    # Iterate through each character in the string
    for char in input_string:
        # Check if the character is a lowercase letter
        if char.islower():
            lowercase_count += 1

    return lowercase_count


# Example usage and testing
if __name__ == "__main__":
    # Test cases to verify the function
    test_strings = [
        "Hello World!",  # Mixed case
        "lowercaseonly",  # All lowercase
        "UPPERCASEONLY",  # No lowercase
        "12345!@#$%",     # No letters
        "",               # Empty string
        "aBcDeFgHiJkLmNoPqRsTuVwXyZ",  # Mixed case with all letters
    ]

    for test in test_strings:
        result = count_lowercase_letters(test)
        print(f"Input: '{test}'")
        print(f"Lowercase count: {result}")
        print("---")
