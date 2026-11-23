import re

def separate_capital_words(text):
    return re.sub(r"([a-z])([A-Z])", r"\1 \2", text)
