def cal_sum(n):
    a = 3
    b = 0
    c = 2
    sum = 5
    
    if n == 0:
        return 3
    if n == 1:
        return 3
    if n == 2:
        return 5
    
    while n > 2:
        d = a + b
        a = b
        b = c
        c = d
        sum = sum + d
        n = n - 1
    
    return sum
