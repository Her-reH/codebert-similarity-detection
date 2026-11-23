def count_elim(num):
    count_elim = 0
    for n in num:
        if isinstance(n, tuple):
            return count_elim  # Return immediately when a tuple is found
        count_elim += 1
    return count_elim  # Return the count if no tuple is found
