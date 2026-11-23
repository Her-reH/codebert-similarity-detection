import re

def locate_adverbs(text):
    adverb_match = re.search(r"\w+ly", text)
    if adverb_match:
        return f"{adverb_match.start()}-{adverb_match.end()}: {adverb_match.group()}"
    return None
