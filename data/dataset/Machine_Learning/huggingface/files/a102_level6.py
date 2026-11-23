import re

def locate_adverbs(input_text):
    """
    Identify and return the first adverb in the given text along with its position.
    :param input_text: The text to search for adverbs
    :return: A string containing the start and end positions of the adverb and the adverb itself
    """
    adverb_pattern = re.compile(r"\b\w+ly\b")
    match = adverb_pattern.search(input_text)
    if match:
        return f"{match.start()}-{match.end()}: {match.group()}"
    return None
