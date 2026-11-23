def count_hex_values(start, end):
    total = 0
    for num in range(start, end + 1):
        if 10 <= num <= 15:
            total += 1
        elif num > 15:
            temp = num
            while temp != 0:
                if temp % 16 >= 10:
                    total += 1
                temp = temp // 16
    return total
