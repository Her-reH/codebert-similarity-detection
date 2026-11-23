def longest_subsequence_with_diff_one(sequence, length):
    # Initialize a dictionary to store the longest subsequence ending with each element
    subsequence_lengths = {}

    for num in sequence:
        # Check for the previous and next numbers in the sequence
        prev_length = subsequence_lengths.get(num - 1, 0)
        next_length = subsequence_lengths.get(num + 1, 0)
        
        # Update the current number's subsequence length
        subsequence_lengths[num] = max(prev_length, next_length) + 1

    # Return the maximum subsequence length found
    return max(subsequence_lengths.values(), default=0)
