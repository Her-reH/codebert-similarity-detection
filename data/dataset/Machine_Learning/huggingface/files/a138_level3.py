from itertools import groupby

def modified_encode(alist):
    # Helper function to process grouped elements
    def ctr_ele(el):
        # If the group has more than one element, return [count, element]
        if len(el) > 1: 
            return [len(el), el[0]]
        # Otherwise, return the single element
        else: 
            return el[0]
    
    # Apply the helper function to each group in the list
    return [ctr_ele(list(group)) for key, group in groupby(alist)]
