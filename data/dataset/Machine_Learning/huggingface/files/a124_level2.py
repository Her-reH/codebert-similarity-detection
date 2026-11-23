import re

def find_pattern(regex, input_text):
    result = re.search(regex, input_text)
    start_pos = result.start()
    end_pos = result.end()
    return (start_pos, end_pos)
