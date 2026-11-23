import re

def text_match_wordz(text):
    # Define a regex pattern to find words containing 'z'
    patterns = '\w*z.\w*'
    # Check if the pattern matches the input text
    if re.search(patterns, text):
        # Return a success message if a match is found
        return 'Found a match!'
    else:
        # Return a failure message if no match is found
        return 'Not matched!'
