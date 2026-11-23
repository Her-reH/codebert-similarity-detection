from sklearn.neighbors import KNeighborsClassifier
import math
import sys
import random
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
from collections import Counter
import json
from sklearn.linear_model import LogisticRegression


def Check_Vow(string, vowels): 
    final = [each for each in string if each in vowels] 
    return(len(final))

from itertools import groupby

def consecutive_duplicates(nums):
    return [key for key, group in groupby(nums)]

def find_even_Pair(A,N): 
    evenPair = 0
    for i in range(0,N): 
        for j in range(i+1,N): 
            if ((A[i] ^ A[j]) % 2 == 0): 
                evenPair+=1
    return evenPair

def even_bit_set_number(n):
    count = 0; res = 0; temp = n
    while(temp > 0):
        if (count % 2 == 1):
            res |= (1 << count)
        count += 1
        temp >>= 1
    return (n | res)

def parallelogram_perimeter(b, h):
    perimeter = 2 * (b * h)
    return perimeter

def rectangle_perimeter(l,b):


  perimeter=2*(l+b)


  return perimeter

def find_Odd_Pair(A,N) :  
    oddPair = 0  
    for i in range(0,N) :    
        for j in range(i+1,N) :    
            if ((A[i] ^ A[j]) % 2 != 0):    
                oddPair+=1    
    return oddPair

def jacobsthal_num(n): 
    dp = [0] * (n + 1) 
    dp[0] = 0
    dp[1] = 1
    for i in range(2, n+1): 
        dp[i] = dp[i - 1] + 2 * dp[i - 2] 
    return dp[n]

def find_Rotations(str):
    tmp = str + str
    n = len(str)
    for i in range(1, n + 1):
        substring = tmp[i: i + n]
        if (str == substring):
            return i
    return n

def substract_elements(test_tup1, test_tup2):


  res = tuple(tuple(a - b for a, b in zip(tup1, tup2))


   for tup1, tup2 in zip(test_tup1, test_tup2))


  return (res)


if __name__ == "__main__":
    pass
