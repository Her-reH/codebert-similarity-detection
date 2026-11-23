from operator import itemgetter

def index_minimum(test_list):
    # Find the element with the smallest second value in the list
    res = min(test_list, key=itemgetter(1))[0]
    # Return the first element of the tuple with the minimum second value
    return res
