def max_occurring_char(s: str) -> str:
    """
    Find the maximum occurring character in a given string.

    Parameters:
    s (str): The input string.

    Returns:
    str: The character that occurs the most in the string.
          If multiple characters have the same maximum frequency, returns the first one encountered.
    """
    # Edge case: If the string is empty, return an empty string
    if not s:
        return ""

    # Create a dictionary to store the frequency of each character
    char_frequency = {}

    # Iterate through the string and count the frequency of each character
    for char in s:
        if char in char_frequency:
            char_frequency[char] += 1
        else:
            char_frequency[char] = 1

    # Find the character with the maximum frequency
    max_char = max(char_frequency, key=char_frequency.get)

    return max_char

# Example usage
if __name__ == "__main__":
    test_cases = [
        "hello world",  # Normal case
        "aabbcc",       # Multiple characters with the same frequency
        "",             # Empty string
        "zzzz",         # All characters are the same
        "12345",        # Numeric characters
        "!@#$%^&*()"    # Special characters
    ]

    for test in test_cases:
        result = max_occurring_char(test)
        print(f"Input: '{test}'")
        print(f"Maximum occurring character: '{result}'")
        print("---")
