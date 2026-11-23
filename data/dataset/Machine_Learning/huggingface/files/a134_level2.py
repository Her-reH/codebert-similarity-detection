import re

def locate_words(input_string):
    return re.findall(r"\b\w{3,5}\b", input_string)
