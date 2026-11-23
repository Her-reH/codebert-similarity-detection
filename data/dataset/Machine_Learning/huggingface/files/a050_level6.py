def add_spaces_to_capitals(input_string):
    result = ""
    for char in input_string:
        if char.isupper() and result:
            result += " "
        result += char
    return result
