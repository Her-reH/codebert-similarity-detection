def count_subsequences(sequence, target):
    length = len(sequence)
    memo = [[0 for x in range(length + 1)]
            for y in range(target + 1)]
    for i in range(1, target + 1):
        for j in range(1, length + 1):
            memo[i][j] = memo[i][j - 1]
            if sequence[j - 1] <= i and sequence[j - 1] > 0:
                memo[i][j] += memo[i // sequence[j - 1]][j - 1] + 1
    return memo[target][length]
