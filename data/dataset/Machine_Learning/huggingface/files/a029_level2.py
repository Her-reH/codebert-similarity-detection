MAX_LIMIT = 1000

def replace_spaces_with_percent20(text):
    text = text.strip()
    length = len(text)
    space_count = text.count(' ')
    updated_length = length + space_count * 2
    if updated_length > MAX_LIMIT:
        return -1
    position = updated_length - 1
    text = list(text)
    for k in range(length - 2, updated_length - 2):
        text.append('0')
    for m in range(length - 1, 0, -1):
        if text[m] == ' ':
            text[position] = '0'
            text[position - 1] = '2'
            text[position - 2] = '%'
            position -= 3
        else:
            text[position] = text[m]
            position -= 1
    return ''.join(text)
