def count_unique_subgroups(input_list):
    output = {}
    for sublist in input_list:
        output.setdefault(tuple(sublist), []).append(1)
    for key, value in output.items():
        output[key] = sum(value)
    return output
