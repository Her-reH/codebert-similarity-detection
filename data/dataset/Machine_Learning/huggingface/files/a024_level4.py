def adjac(ele, sub=None):
    if sub is None:
        sub = []
    if not ele:
        yield sub
    else:
        for j in range(ele[0] - 1, ele[0] + 2):
            yield from adjac(ele[1:], sub + [j])

def get_coordinates(test_tup):
    return list(adjac(test_tup))
