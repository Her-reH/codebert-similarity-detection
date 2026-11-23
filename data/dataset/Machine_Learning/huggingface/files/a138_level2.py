from itertools import groupby

def custom_encode(input_list):
    def process_element(element):
        if len(element) > 1: return [len(element), element[0]]
        else: return element[0]
    return [process_element(list(group)) for key, group in groupby(input_list)]
