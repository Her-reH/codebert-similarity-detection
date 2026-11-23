def split_Array(arr, size, split_index):
    first_part = arr[:split_index]
    return arr[split_index::] + first_part[::]
