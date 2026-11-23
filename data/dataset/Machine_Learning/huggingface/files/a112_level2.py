def find_symmetric_pairs(input_list):
    symmetric_pairs = set(input_list) & {(y, x) for x, y in input_list}
    result = {(x, y) for x, y in symmetric_pairs if x < y}
    return result
