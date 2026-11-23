def remove_length(test_str, K):
    # Split the input string into individual words
    temp = test_str.split()
    # Filter out words that have a length equal to K
    res = [ele for ele in temp if len(ele) != K]
    # Join the remaining words back into a single string
    res = ' '.join(res)
    # Return the final result
    return res
