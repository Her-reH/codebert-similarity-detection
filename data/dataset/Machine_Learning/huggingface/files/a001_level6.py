import re

def get_quoted_strings(input_text):
    """
    Extracts all substrings enclosed in double quotes from the input text.
    :param input_text: The text to search for quoted strings
    :return: A list of all quoted substrings
    """
    pattern = re.compile(r'"(.*?)"')
    matches = pattern.finditer(input_text)
    return [match.group(1) for match in matches]
