import re

def extract_quotation(text1):
    # This function extracts all substrings enclosed in double quotes from the input text.
    # It uses a regular expression to find matches between double quotes.
    return (re.findall(r'"(.*?)"', text1))
