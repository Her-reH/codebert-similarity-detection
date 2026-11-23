import re

def capital_words_spaces(input_string):
    # Use regex to insert spaces before capital letters
    modified_string = re.sub(r"(\w)([A-Z])", r"\1 \2", input_string)
    return modified_string
