def remove_replica(test_tup):
    res = tuple()
    temp = set()
    
    for ele in test_tup:
        if ele not in temp:
            temp.add(ele)
            res += (ele,)
        else:
            res += ('MSP',)
    
    return res
