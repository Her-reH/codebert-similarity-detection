def first_Factorial_Divisible_Number(x):
    i = 1
    fact = 1
    while True:
        fact *= i
        if fact % x == 0:
            break
        i += 1
    return i
