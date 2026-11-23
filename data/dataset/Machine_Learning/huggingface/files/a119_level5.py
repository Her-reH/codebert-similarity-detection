def find_Nth_Digit(p, q, N):
    for _ in range(N):
        p *= 10
        res = p // q
        p %= q
    return res
