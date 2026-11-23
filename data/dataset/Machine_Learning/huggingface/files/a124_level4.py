import re

def search_literal(pattern, text):
    # Perform the search and store the match object
    match = re.search(pattern, text)
    
    # Extract the start and end positions
    e = match.end()
    s = match.start()
    
    # Return the tuple with start and end positions
    return (s, e)
