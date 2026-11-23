def append_formatted_string(items, template):
    formatted_strings = [template.format(item) for item in items]
    return formatted_strings
