from itertools import groupby

def modified_encode(alist):
    def process_element(el):
        if len(el) > 1:
            return [len(el), el[0]]
        else:
            return el[0]
    result = []
    for key, group in groupby(alist):
        result.append(process_element(list(group)))
    return result
