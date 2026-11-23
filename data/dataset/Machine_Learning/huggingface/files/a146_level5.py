def ncr_modp(n, r, p):
    C = [0] * (r + 1)
    C[0] = 1
    i = 1
    while i <= n:
        j = min(i, r)
        while j > 0:
            C[j] = (C[j] + C[j - 1]) % p
            j -= 1
        i += 1
    return C[r]
