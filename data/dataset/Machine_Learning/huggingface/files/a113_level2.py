def merge_tuples(input_list):
    output = []
    for item in input_list:
        if output and output[-1][0] == item[0]:
            output[-1].extend(item[1:])
        else:
            output.append([element for element in item])
    output = list(map(tuple, output))
    return output
