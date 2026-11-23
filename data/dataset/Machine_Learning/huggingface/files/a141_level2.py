import re

def find_word_with_z(input_text):
        regex_pattern = '\w*z.\w*'
        if re.search(regex_pattern, input_text):
                return 'Found a match!'
        else:
                return 'Not matched!'
