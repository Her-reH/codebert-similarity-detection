def calculate_digit_sum(numbers):
    return sum(int(digit) for num in numbers for digit in str(num) if digit.isdigit())
