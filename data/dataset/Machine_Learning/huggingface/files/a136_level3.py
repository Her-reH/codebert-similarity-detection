import re

def is_valid_URL(url_string):
    # Define a regular expression pattern to validate URLs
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
    if url_string is None:
        return False
    # Search for the pattern in the input string
    if re.search(compiled_pattern, url_string):
        return True
    else:
        return False
