import re

def find_char(text):
    words = re.findall(r"\b\w+\b", text)  # Find all words in the text
    result = []
    for word in words:
        if 3 <= len(word) <= 5:  # Check if the word length is between 3 and 5
            result.append(word)
    return result
