from collections import Counter

def assign_freq(test_list):
    freq_dict = Counter(test_list)
    res = []
    for key, val in freq_dict.items():
        res.append((*key, val))
    return str(res)
