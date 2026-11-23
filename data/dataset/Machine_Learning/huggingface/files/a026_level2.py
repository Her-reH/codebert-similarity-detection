def longest_subsequence_with_difference_one(sequence, length):
    dynamic_programming = [1 for _ in range(length)]
    for i in range(length):
        for j in range(i):
            if ((sequence[i] == sequence[j] + 1) or (sequence[i] == sequence[j] - 1)):
                dynamic_programming[i] = max(dynamic_programming[i], dynamic_programming[j] + 1)
    max_length = 1
    for i in range(length):
        if (max_length < dynamic_programming[i]):
            max_length = dynamic_programming[i]
    return max_length
