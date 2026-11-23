def sum_of_amicable_numbers(max_num):
    """
    Calculate the sum of all amicable numbers up to a given limit.
    :param max_num: The upper limit for finding amicable numbers
    :return: The sum of all amicable numbers found
    """
    if not isinstance(max_num, int):
        return "Input must be an integer!"
    if max_num < 1:
        return "Input must be greater than 0!"

    def calculate_divisor_sum(n):
        """Helper function to calculate the sum of proper divisors of a number."""
        return sum(i for i in range(1, n) if n % i == 0)

    amicable_pairs = set()
    for i in range(2, max_num + 1):
        if i in amicable_pairs:
            continue
        sum_divisors = calculate_divisor_sum(i)
        if sum_divisors != i and calculate_divisor_sum(sum_divisors) == i:
            amicable_pairs.add(i)
            amicable_pairs.add(sum_divisors)

    return sum(amicable_pairs)
