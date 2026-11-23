import re

def find_pattern(input_text):
    """
    Check if the input text contains a pattern that starts with 'a' and is followed by zero or more 'b's.
    :param input_text: The text to search for the pattern
    :return: A message indicating whether the pattern was found
    """
    pattern = re.compile(r'a(b*)')
    match = pattern.search(input_text)
    return 'Found a match!' if match else 'Not matched!'
