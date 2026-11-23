def remove_column(list1, n):
    return [row[:n] + row[n+1:] for row in list1]
