import sys
from sklearn.model_selection import train_test_split
import math
import numpy as np
from sklearn.pipeline import Pipeline
from pathlib import Path
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression


import re

def remove_splchar(text):
    pattern = re.compile('[\W_]+')
    return (pattern.sub('', text))

def average_Odd(n):
    if (n % 2 == 0):
        return ("Invalid Input")
        return -1
    sm = 0
    count = 0
    while (n >= 1):
        count = count + 1
        sm = sm + n
        n = n - 2
    return sm // count

def get_pell(n): 
    if (n <= 2): 
        return n 
    a = 1
    b = 2
    for i in range(3, n+1): 
        c = 2 * b + a 
        a = b 
        b = c 
    return b

def geometric_sum(n):
    if n < 0:
        return 0
    else:
        return 1 / (pow(2, n)) + geometric_sum(n - 1)

def max_sum(arr, n):
    MSIBS = arr[:]
    for i in range(n):
        for j in range(0, i):
            if arr[i] > arr[j] and MSIBS[i] < MSIBS[j] + arr[i]:
                MSIBS[i] = MSIBS[j] + arr[i]
    MSDBS = arr[:]
    for i in range(1, n + 1):
        for j in range(1, i):
            if arr[-i] > arr[-j] and MSDBS[-i] < MSDBS[-j] + arr[-i]:
                MSDBS[-i] = MSDBS[-j] + arr[-i]
    max_sum = float("-Inf")
    for i, j, k in zip(MSIBS, MSDBS, arr):
        max_sum = max(max_sum, i + j - k)
    return max_sum

def volume_cuboid(l, w, h):
    volume = l * w * h
    return volume

def remove_negs(num_list):
    for item in num_list:
        if item < 0:
            num_list.remove(item)
    return num_list

import re

def is_decimal(num):
    num_fetch = re.compile(r"""^[0-9]+(\.[0-9]{1,2})?$""")
    result = num_fetch.search(num)
    return bool(result)

def count_char(string, char):
    count = 0
    for i in range(len(string)):
        if string[i] == char:
            count += 1
    return count

def sum_nums(x, y, m, n):
    sum_nums = x + y
    if sum_nums in range(m, n):
        return 20
    else:
        return sum_nums

def common_element(list1, list2):
    result = False
    for x in list1:
        for y in list2:
            if x == y:
                result = True
                return result

def topbottom_surfacearea(r):
    toporbottomarea = 3.1415 * r * r
    return toporbottomarea

def get_Char(strr):  
    summ = 0  
    for i in range(len(strr)):  
        summ += (ord(strr[i]) - ord('a') + 1)  
    if (summ % 26 == 0):  
        return ord('z')  
    else:  
        summ = summ % 26  
        return chr(ord('a') + summ - 1)

NO_OF_CHARS = 256

def str_to_list(string):
    temp = []
    for x in string:
        temp.append(x)
    return temp

def lst_to_string(List):
    return ''.join(List)

def get_char_count_array(string):
    count = [0] * NO_OF_CHARS
    for i in string:
        count[ord(i)] += 1
    return count

def remove_dirty_chars(string, second_string):
    count = get_char_count_array(second_string)
    ip_ind = 0
    res_ind = 0
    temp = ''
    str_list = str_to_list(string)
    while ip_ind != len(str_list):
        temp = str_list[ip_ind]
        if count[ord(temp)] == 0:
            str_list[res_ind] = str_list[ip_ind]
            res_ind += 1
        ip_ind += 1
    return lst_to_string(str_list[0:res_ind])


if __name__ == "__main__":
    pass
