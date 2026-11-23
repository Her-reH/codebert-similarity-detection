import re

def locate_adverbs(input_text):
    for match in re.finditer(r"\w+ly", input_text):
        return ('%d-%d: %s' % (match.start(), match.end(), match.group(0)))
