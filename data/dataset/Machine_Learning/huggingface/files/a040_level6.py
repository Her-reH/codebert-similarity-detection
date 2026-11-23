def are_permutations(s1, s2):
    """
    Check if two strings are permutations of each other using character frequency counting.
    :param s1: First string
    :param s2: Second string
    :return: True if they are permutations, False otherwise
    """
    if len(s1) != len(s2):
        return False
    
    # Create a frequency dictionary for characters in s1
    freq = {}
    for char in s1:
        freq[char] = freq.get(char, 0) + 1
    
    # Decrement frequency for characters in s2
    for char in s2:
        if char not in freq:
            return False
        freq[char] -= 1
        if freq[char] < 0:
            return False
    
    return True
