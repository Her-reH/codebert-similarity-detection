import re

def is_valid_URL(input_string):
    # Define the regex pattern for a valid URL
    pattern = (
        "((http|https)://)(www.)?" +
        "[a-zA-Z0-9@:%._\\+~#?&//=]" +
        "{2,256}\\.[a-z]" +
        "{2,6}\\b([-a-zA-Z0-9@:%" +
        "._\\+~#?&//=]*)"
    )
    
    # Compile the regex pattern
    compiled_pattern = re.compile(pattern)
    
    # Check if the input string is None
    if input_string is None:
        return False
    
    # Search for the pattern in the input string
    match = re.search(compiled_pattern, input_string)
    
    # Return True if a match is found, otherwise False
    if match:
        return True
    else:
        return False
