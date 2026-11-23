def merge_tuples(input_list):
    merged = []
    for item in input_list:
        if merged and merged[-1][0] == item[0]:
            merged[-1] = merged[-1] + item[1:]
        else:
            merged.append(list(item))
    merged = [tuple(x) for x in merged]
    return merged
