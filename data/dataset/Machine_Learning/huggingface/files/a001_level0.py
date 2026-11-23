import re

def extract_quoted_values(text: str) -> list:
    """
    Extracts values between quotation marks in a given string using regex.

    Parameters:
    text (str): The input string to search for quoted values.

    Returns:
    list: A list of all values found between quotation marks.
    """
    # Use regex to find all substrings between single or double quotation marks
    # The pattern matches anything between quotes, including empty strings
    quoted_values = re.findall(r'["\'](.*?)["\']', text)
    
    return quoted_values

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        'This is a "test" string with "quoted values".',  # Double quotes
        "Here's a 'single quoted' example.",             # Single quotes
        'Mixed "quotes" and \'single quotes\'.',         # Mixed quotes
        'No quotes here.',                               # No quotes
        'Empty "" quotes.',                              # Empty quotes
        'Escaped \\"quotes\\" example.',                 # Escaped quotes
        'Multiple "values" in "one" string.'             # Multiple values
    ]

    for test in test_cases:
        result = extract_quoted_values(test)
        print(f"Input: {test}")
        print(f"Extracted values: {result}")
        print("---")
