import re

def capital_words_spaces(str1):
    # This function inserts spaces between words that start with uppercase letters.
    # It uses a regular expression to find patterns where a lowercase letter is followed by an uppercase letter.
    # The substitution adds a space between these two letters.
    return re.sub(r"(\w)([A-Z])", r"\1 \2", str1)
