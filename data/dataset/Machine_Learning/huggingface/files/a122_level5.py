def find_Max_Num(arr, n):
    arr.sort(reverse=True)
    num = 0
    i = 0
    while i < n:
        num = num * 10 + arr[i]
        i += 1
    return num
