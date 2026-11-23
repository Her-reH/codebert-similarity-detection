from collections import defaultdict

def get_unique(test_list):
    res = defaultdict(list)
    for sub in test_list:
        res[sub[1]].append(sub[0])
    res = {key: len(set(values)) for key, values in res.items()}
    return str(res)
