import re

def text_match(text):
    # Define the pattern to search for 'a' followed by zero or more 'b's (non-greedy)
    patterns = 'ab*?'
    # Check if the pattern exists in the input text
    if re.search(patterns, text):
        # Return a success message if a match is found
        return 'Found a match!'
    else:
        # Return a failure message if no match is found
        return 'Not matched!'
