def replace_spaces(input_string: str) -> str:
    """
    Replace all spaces in the input string with '%20'.

    Parameters:
    input_string (str): The string in which spaces need to be replaced.

    Returns:
    str: The modified string with spaces replaced by '%20'.
    """
    # Edge case: If the input string is empty, return it as is
    if not input_string:
        return input_string

    # Use the built-in replace() method to replace spaces with '%20'
    # This is efficient and concise
    return input_string.replace(" ", "%20")

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        "Hello World",  # Normal case with spaces
        "NoSpacesHere",  # No spaces
        "",  # Empty string
        "   ",  # Only spaces
        "This is a test.",  # Multiple spaces
        " LeadingAndTrailingSpaces ",  # Spaces at the beginning and end
    ]

    for test in test_cases:
        result = replace_spaces(test)
        print(f"Input: '{test}'")
        print(f"Output: '{result}'")
        print("---")
