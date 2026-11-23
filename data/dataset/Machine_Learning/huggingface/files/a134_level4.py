import re

def find_char(text):
    # Define the regex pattern
    pattern = r"\b\w{3,5}\b"
    # Use the pattern to find matches in the text
    matches = re.findall(pattern, text)
    # Return the list of matches
    return matches
