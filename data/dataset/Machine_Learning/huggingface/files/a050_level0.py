import re

def add_spaces_to_camel_case(text: str) -> str:
    """
    Adds spaces between words starting with capital letters in a given string.

    Parameters:
    text (str): The input string to process.

    Returns:
    str: The modified string with spaces inserted between camel case words.
    """
    # Use regex to find capital letters and insert a space before them
    # The pattern (?<=[a-z])(?=[A-Z]) matches the position between a lowercase and uppercase letter
    modified_text = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', text)
    
    return modified_text

# Example usage
if __name__ == "__main__":
    test_cases = [
        "HelloWorld",          # Simple camel case
        "ThisIsATest",         # Multiple camel case words
        "noCamelCaseHere",     # No camel case
        "Single",              # Single word
        "",                    # Empty string
        "Already Spaced",      # Already has spaces
        "MixedCaseWithNumbers123",  # Camel case with numbers
    ]

    for test in test_cases:
        result = add_spaces_to_camel_case(test)
        print(f"Input: '{test}'")
        print(f"Output: '{result}'")
        print("---")
