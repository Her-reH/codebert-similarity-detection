from collections import Counter

def assign_freq(test_list):
    # Create a Counter object to count frequencies
    frequency_counter = Counter(test_list)
    
    # Transform the Counter items into the desired format
    result = [(key[0], key[1], value) for key, value in frequency_counter.items()]
    
    # Return the result as a string
    return str(result)
