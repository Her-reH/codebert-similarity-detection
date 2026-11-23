def check_distinct(test_tup):
    temp = set()
    res = True
    for ele in test_tup:
        if ele in temp:
            res = False
            break
        else:
            temp.add(ele)
    return res
