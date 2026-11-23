import re

def match_a_followed_by_bs(input_string: str) -> bool:
    """
    Matches a string that has an 'a' followed by zero or more 'b's.

    Parameters:
    input_string (str): The string to be checked.

    Returns:
    bool: True if the string matches the pattern, False otherwise.
    """
    # Define the regular expression pattern
    pattern = r'^ab*$'
    
    # Use re.match to check if the entire string matches the pattern
    if re.match(pattern, input_string):
        return True
    else:
        return False

# Example usage
if __name__ == "__main__":
    test_cases = [
        "a",       # Valid: 'a' followed by zero 'b's
        "ab",      # Valid: 'a' followed by one 'b'
        "abb",     # Valid: 'a' followed by two 'b's
        "ac",      # Invalid: 'a' followed by 'c'
        "b",       # Invalid: starts with 'b'
        "aab",     # Invalid: two 'a's
        "",        # Invalid: empty string
        "abbbbb"   # Valid: 'a' followed by multiple 'b's
    ]

    for test in test_cases:
        result = match_a_followed_by_bs(test)
        print(f"Input: '{test}' -> Match: {result}")
