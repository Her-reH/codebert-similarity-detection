import re

def remove_all_spaces(text):
    # This function removes all whitespace characters from the input text
    # text: input string
    # Returns: string with all spaces removed
    return re.sub(r'\s+', '', text)
