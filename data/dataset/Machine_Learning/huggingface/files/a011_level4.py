def count_occurrences(s):
    total_count = 0
    
    for index in range(len(s) - 2):  # Adjusted the range to prevent index out of bounds
        if s[index] == 's' and s[index + 1] == 't' and s[index + 2] == 'd':
            total_count += 1
            
    return total_count
