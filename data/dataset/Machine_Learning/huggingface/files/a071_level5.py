def bell_number(n):
    bell = [[0] * (n + 1) for _ in range(n + 1)]
    bell[0][0] = 1
    i = 1
    while i <= n:
        bell[i][0] = bell[i - 1][i - 1]
        j = 1
        while j <= i:
            bell[i][j] = bell[i - 1][j - 1] + bell[i][j - 1]
            j += 1
        i += 1
    return bell[n][0]
