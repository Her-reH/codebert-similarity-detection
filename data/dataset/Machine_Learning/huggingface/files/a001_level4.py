import re

def extract_quotation(text1):
    pattern = r'"(.*?)"'
    matches = re.findall(pattern, text1)
    return matches
