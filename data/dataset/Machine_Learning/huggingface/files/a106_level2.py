import re

def strip_spaces(input_string):
    return re.sub(r'\s+', '', input_string)
