from operator import itemgetter

def find_min_index(input_list):
    min_index = min(input_list, key=itemgetter(1))[0]
    return min_index
