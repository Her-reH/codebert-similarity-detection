def extract_singly(test_list):
    temp = set()
    res = []
    
    for inner in test_list:
        for ele in inner:
            if ele not in temp:
                res.append(ele)
                temp.add(ele)
                
    return res
