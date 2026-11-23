def find_symmetric_pairs(pairs):
    symmetric = set()
    for (a, b) in pairs:
        if (b, a) in pairs and a < b:
            symmetric.add((a, b))
    return symmetric
