import re

def find_pattern(pattern, text):
    match = re.search(pattern, text)
    if match:
        start = match.start()
        end = match.end()
        return (start, end)
    return None
