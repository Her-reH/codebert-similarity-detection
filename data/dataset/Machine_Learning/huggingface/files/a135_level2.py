def shanks_number(k): 
    if k == 0 or k == 1: 
        return 1
    return 2 * shanks_number(k - 1) + shanks_number(k - 2)
