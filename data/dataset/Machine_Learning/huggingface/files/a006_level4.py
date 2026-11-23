def max_volume(s):
    maxvalue = 0
    for j in range(s):
        for i in range(s - 1):
            k = s - i - j
            maxvalue = max(maxvalue, i * j * k)
    return maxvalue
