import re

def find_pattern_positions(pattern, text):
    """
    Find the start and end positions of a pattern in the given text.
    :param pattern: The regular expression pattern to search for
    :param text: The text to search within
    :return: A tuple containing the start and end positions of the match
    """
    result = re.search(pattern, text)
    if result:
        return (result.span()[0], result.span()[1])
    return None
