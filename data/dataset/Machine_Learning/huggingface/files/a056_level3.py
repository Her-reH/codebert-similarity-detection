from collections import Counter

def assign_freq(test_list):
    # Create a list of tuples with elements and their frequencies
    res = [(*key, val) for key, val in Counter(test_list).items()]
    # Return the result as a string
    return (str(res))
