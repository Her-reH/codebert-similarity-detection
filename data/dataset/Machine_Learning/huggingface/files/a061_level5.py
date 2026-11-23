def add_pairwise(test_tup):
    res = []
    for idx in range(len(test_tup) - 1):
        res.append(test_tup[idx] + test_tup[idx + 1])
    return tuple(res)
