def greatest_common_divisor(a, b):
    gcd_value = 1
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            gcd_value = i
    return gcd_value

def count_common_divisors(p, q):
    gcd_result = greatest_common_divisor(p, q)
    count = 0
    limit = int(gcd_result ** 0.5)
    for i in range(1, limit + 1):
        if gcd_result % i == 0:
            count += 2
            if i == gcd_result // i:
                count -= 1
    return count
