def sum_of_digits(nums):
    # This function calculates the total sum of all digits in the given list of numbers.
    # It iterates through each number, converts it to a string, and sums up the digits.
    return sum(int(el) for n in nums for el in str(n) if el.isdigit())
