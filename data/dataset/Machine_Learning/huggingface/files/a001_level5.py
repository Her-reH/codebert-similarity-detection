import re

def get_quotes(input_text):
    matches = []
    for match in re.finditer(r'"(.*?)"', input_text):
        matches.append(match.group(1))
    return matches
