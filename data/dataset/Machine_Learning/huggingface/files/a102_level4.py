import re

def find_adverbs(text):
    adverb_matches = re.finditer(r"\w+ly", text)
    for match in adverb_matches:
        start = match.start()
        end = match.end()
        adverb = match.group(0)
        return f"{start}-{end}: {adverb}"
