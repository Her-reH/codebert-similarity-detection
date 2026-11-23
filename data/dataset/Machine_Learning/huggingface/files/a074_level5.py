def flatten_list(input_list):
    flattened = []
    if not input_list:
        return flattened
    stack = [list(input_list)]
    while stack:
        current = stack.pop()
        item = current.pop()
        if current:
            stack.append(current)
        if isinstance(item, list):
            if item:
                stack.append(list(item))
        else:
            flattened.append(item)
    flattened.reverse()
    return flattened
