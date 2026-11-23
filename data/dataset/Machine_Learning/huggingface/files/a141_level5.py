import re

def find_word_with_z(input_text):
    pattern = r'\b\w*z\w*\b'
    if re.search(pattern, input_text):
        return 'Match found!'
    else:
        return 'No match!'
