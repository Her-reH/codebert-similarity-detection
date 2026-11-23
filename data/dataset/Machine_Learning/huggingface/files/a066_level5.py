def append_string(items, text):
    result = []
    for item in items:
        result.append(text.format(item))
    return result
