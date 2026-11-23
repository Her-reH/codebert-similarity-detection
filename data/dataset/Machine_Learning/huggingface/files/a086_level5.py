def count_Hexadecimal(L, R):
    count = 0
    for num in range(L, R + 1):
        if 10 <= num <= 15:
            count += 1
        elif num > 15:
            temp = num
            while temp != 0:
                if temp % 16 >= 10:
                    count += 1
                temp = temp // 16
    return count
