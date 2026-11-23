def flatten_list(list1):
    result_list = []
    if not list1: 
        return result_list
    
    stack = [list(list1)]
    
    while stack:
        c_num = stack.pop()
        next = c_num.pop()
        
        if isinstance(next, list):
            if next: 
                stack.append(list(next))
        else: 
            result_list.append(next)
            
        if c_num: 
            stack.append(c_num)
    
    result_list.reverse()
    return result_list
