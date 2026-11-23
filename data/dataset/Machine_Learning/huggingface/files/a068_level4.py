def sequence(n):
    if n == 2 or n == 1:
        return 1
    else:
        first_part = sequence(n - 1)
        second_part = sequence(n - first_part)
        return sequence(first_part) + second_part
