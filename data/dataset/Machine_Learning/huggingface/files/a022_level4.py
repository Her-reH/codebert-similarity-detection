def decimal_to_binary(n):
    binary_representation = bin(n)
    stripped_binary = binary_representation.replace("0b", "")
    return stripped_binary
