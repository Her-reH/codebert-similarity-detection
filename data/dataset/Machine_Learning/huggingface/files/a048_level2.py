from itertools import combinations

def generate_pairs(input_list):
    result = [(y1 + x1, y2 + x2) for (x1, x2), (y1, y2) in combinations(input_list, 2)]
    return result
