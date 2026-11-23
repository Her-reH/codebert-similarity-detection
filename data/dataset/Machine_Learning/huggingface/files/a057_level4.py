from collections import defaultdict

def get_unique(test_list):
    res_dict = dict()
    res = defaultdict(list)
    
    for sub in test_list:
        res[sub[1]].append(sub[0])
    
    res = dict(res)
    
    for key in res:
        unique_values = set(res[key])
        res_dict[key] = len(unique_values)
    
    return str(res_dict)
