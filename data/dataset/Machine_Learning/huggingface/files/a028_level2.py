def check_monotonicity(sequence):
    return (all(sequence[j] <= sequence[j + 1] for j in range(len(sequence) - 1)) or
            all(sequence[j] >= sequence[j + 1] for j in range(len(sequence) - 1)))
