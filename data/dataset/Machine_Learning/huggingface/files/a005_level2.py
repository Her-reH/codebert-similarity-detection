import re

def find_pattern(input_text):
    regex_pattern = 'ab*?'
    if re.search(regex_pattern, input_text):
        return 'Found a match!'
    else:
        return 'Not matched!'
