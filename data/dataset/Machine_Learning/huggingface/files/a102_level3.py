import re

def find_adverbs(text):
    # Iterate through the text to locate adverbs ending with 'ly'
    for m in re.finditer(r"\w+ly", text):
        # Return the start and end positions along with the adverb found
        return ('%d-%d: %s' % (m.start(), m.end(), m.group(0)))
