def friendly_numbers_total(max_value):
    if not isinstance(max_value, int):
        return "Input is not an integer!"
    if max_value < 1:
        return "Input must be bigger than 0!"
    friendly_pairs = set()
    for number in range(2, max_value + 1):
        if number in friendly_pairs:
            continue
        sum_divisors = sum([divisor for divisor in range(1, number) if number % divisor == 0])
        sum_divisors2 = sum([divisor for divisor in range(1, sum_divisors) if sum_divisors % divisor == 0])
        if number == sum_divisors2 and number != sum_divisors:
            friendly_pairs.add(number)
            friendly_pairs.add(sum_divisors2)
    return sum(friendly_pairs)
