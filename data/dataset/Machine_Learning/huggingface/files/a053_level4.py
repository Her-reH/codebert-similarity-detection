def group_keyvalue(l):
    result = {}
    for pair in l:
        key, value = pair
        if key not in result:
            result[key] = []
        result[key].append(value)
    return result
