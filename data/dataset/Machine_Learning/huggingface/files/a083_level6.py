def calculate_sequence_sum(terms):
    """
    Calculate the sum of a sequence based on specific rules.
    :param terms: The number of terms in the sequence
    :return: The sum of the sequence
    """
    if terms == 0 or terms == 1:
        return 3
    if terms == 2:
        return 5
    
    sequence = [3, 0, 2]  # Initialize the sequence
    total_sum = 5  # Sum of the first 3 terms
    
    for i in range(3, terms + 1):
        next_term = sequence[-3] + sequence[-2]
        sequence.append(next_term)
        total_sum += next_term
    
    return total_sum
