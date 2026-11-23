def sum_of_digits(nums):
    total = 0
    for number in nums:
        for char in str(number):
            if char.isdigit():
                total += int(char)
    return total
