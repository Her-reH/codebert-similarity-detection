def adjacent(ele, sub=[]):
    if not ele:
        yield sub
    else:
        for j in range(ele[0] - 1, ele[0] + 2):
            for idx in adjacent(ele[1:], sub + [j]):
                yield idx

def generate_coordinates(test_tup):
    result = list(adjacent(test_tup))
    return result
