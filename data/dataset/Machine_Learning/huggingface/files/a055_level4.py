def sum_of_digits(nums):
    total = 0
    for number in nums:
        for character in str(number):
            if character.isdigit():
                total += int(character)
    return total
