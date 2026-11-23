def hamming_Distance(num1, num2):
    xor_result = num1 ^ num2
    count = 0
    for _ in range(xor_result.bit_length()):
        count += xor_result % 2
        xor_result //= 2
    return count
