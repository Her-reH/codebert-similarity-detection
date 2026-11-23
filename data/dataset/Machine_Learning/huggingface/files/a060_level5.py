def split_list(S, step):
    result = []
    for i in range(step):
        sublist = []
        for j in range(i, len(S), step):
            sublist.append(S[j])
        result.append(sublist)
    return result
