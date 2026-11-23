def remove_whitespace(input_string: str) -> str:
    """
    Remove all whitespaces from the input string.

    Parameters:
    input_string (str): The string from which whitespaces need to be removed.

    Returns:
    str: The string with all whitespaces removed.
    """
    # Use the str.replace() method to remove all spaces
    # Alternatively, use a more robust approach with str.join() and str.split()
    # Here, we use str.replace() for simplicity and efficiency
    return input_string.replace(" ", "")

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        "Hello World",  # Normal case with spaces
        "  Leading and trailing spaces  ",  # Leading and trailing spaces
        "NoSpacesHere",  # No spaces at all
        "   ",           # Only spaces
        "",              # Empty string
        "Multiple   Spaces   Between   Words"  # Multiple spaces between words
    ]

    for test in test_cases:
        result = remove_whitespace(test)
        print(f"Input: '{test}'")
        print(f"Output: '{result}'")
        print("---")
