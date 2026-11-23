import re

def search_literal(pattern, text):
    # Find the first occurrence of the pattern in the text
    match = re.search(pattern, text)
    # Get the starting index of the match
    s = match.start()
    # Get the ending index of the match
    e = match.end()
    # Return the start and end positions as a tuple
    return (s, e)
