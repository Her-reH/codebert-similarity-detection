import math

def is_polite(n):
    n = n + 1
    log_value = math.log(n, 2)
    log_value = math.log(n + log_value, 2)
    return int(n + log_value)
