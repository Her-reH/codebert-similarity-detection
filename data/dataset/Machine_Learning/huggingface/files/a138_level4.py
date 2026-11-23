from itertools import groupby

def modified_encode(alist):
    def ctr_ele(el):
        return [len(el), el[0]] if len(el) > 1 else el[0]
    
    grouped = groupby(alist)
    processed = [ctr_ele(list(group)) for key, group in grouped]
    
    return processed
