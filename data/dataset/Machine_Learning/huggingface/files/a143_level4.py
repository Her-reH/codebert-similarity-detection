def first_Factorial_Divisible_Number(x):
    fact = 1
    i = 1
    while True:
        fact *= i
        if fact % x == 0:
            break
        i += 1
    return i
