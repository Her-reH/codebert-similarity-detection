import re

def find_pattern(text):
    pattern = 'ab*?'
    return 'Found a match!' if re.search(pattern, text) else 'Not matched!'
