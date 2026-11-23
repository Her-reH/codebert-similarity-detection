from itertools import combinations

def find_combinations(test_list):
    # Generate all possible pairs of tuples and concatenate their elements
    result = [(b1 + a1, b2 + a2) for (a1, a2), (b1, b2) in combinations(test_list, 2)]
    # Return the list of concatenated tuples
    return result
