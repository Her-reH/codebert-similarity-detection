import re

def find_char(text):
    # This function identifies words with 3 to 5 characters in the input text
    return (re.findall(r"\b\w{3,5}\b", text))
