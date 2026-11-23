def list_split(S, step):
    result = []
    for i in range(step):
        sliced = S[i::step]
        result.append(sliced)
    return result
