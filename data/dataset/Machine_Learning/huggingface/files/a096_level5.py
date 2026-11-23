def find_min_number(arr, size):
    count_odd = sum(1 for num in arr[:size] if num % 2 != 0)
    return 1 if count_odd % 2 else 2
