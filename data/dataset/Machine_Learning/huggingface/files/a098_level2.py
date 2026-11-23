def calculate_hamming_distance(num1, num2):
    xor_result = num1 ^ num2
    count = 0
    while xor_result > 0:
        count += xor_result & 1
        xor_result >>= 1
    return count
