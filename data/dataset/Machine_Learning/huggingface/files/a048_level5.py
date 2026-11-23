from itertools import combinations

def find_combinations(test_list):
    res = []
    for pair in combinations(test_list, 2):
        (a1, a2), (b1, b2) = pair
        res.append((b1 + a1, b2 + a2))
    return res
