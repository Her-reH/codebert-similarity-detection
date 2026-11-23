from collections import defaultdict

def find_unique_elements(input_list):
    temp_dict = defaultdict(list)
    for item in input_list:
        temp_dict[item[1]].append(item[0])
    temp_dict = dict(temp_dict)
    result_dict = dict()
    for k in temp_dict:
        result_dict[k] = len(list(set(temp_dict[k])))
    return str(result_dict)
