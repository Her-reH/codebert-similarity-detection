import re

def get_quoted_strings(input_text):
    return re.findall(r'"(.*?)"', input_text)
