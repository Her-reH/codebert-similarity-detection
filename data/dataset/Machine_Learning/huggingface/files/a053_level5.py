def group_keyvalue(lst):
    result = {}
    for key, value in lst:
        if key not in result:
            result[key] = []
        result[key].append(value)
    return result
