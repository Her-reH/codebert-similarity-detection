import re

def remove_all_spaces(text):
    # Use regex to eliminate all whitespace characters
    cleaned_text = re.sub(r'\s+', '', text)
    return cleaned_text
