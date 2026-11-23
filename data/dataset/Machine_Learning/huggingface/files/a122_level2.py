def get_max_number(numbers, size):
    numbers.sort(reverse=True)
    max_num = numbers[0]
    for j in range(1, size):
        max_num = max_num * 10 + numbers[j]
    return max_num
