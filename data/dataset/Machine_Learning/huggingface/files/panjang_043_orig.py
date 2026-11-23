import sys
from sklearn.neighbors import KNeighborsClassifier
import math
import matplotlib.pyplot as plt
from collections import Counter
import json
import random
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.linear_model import LogisticRegression
import pandas as pd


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


    return evenPair;

def even_bit_set_number(n): 


    count = 0;res = 0;temp = n 


    while(temp > 0): 


        if (count % 2 == 1): 


            res |= (1 << count)


        count+=1


        temp >>= 1


    return (n | res)

def parallelogram_perimeter(b,h):


  perimeter=2*(b*h)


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


    for i in range(1,n + 1): 


        substring = tmp[i: i+n] 


        if (str == substring): 


            return i 


    return n

def substract_elements(test_tup1, test_tup2):


  res = tuple(tuple(a - b for a, b in zip(tup1, tup2))


   for tup1, tup2 in zip(test_tup1, test_tup2))


  return (res)

def max_run_uppercase(test_str):


  cnt = 0


  res = 0


  for idx in range(0, len(test_str)):


    if test_str[idx].isupper():


      cnt += 1


    else:


      res = cnt


      cnt = 0


  if test_str[len(test_str) - 1].isupper():


    res = cnt


  return (res)

def cal_electbill(units):


 if(units < 50):


    amount = units * 2.60


    surcharge = 25


 elif(units <= 100):


    amount = 130 + ((units - 50) * 3.25)


    surcharge = 35


 elif(units <= 200):


    amount = 130 + 162.50 + ((units - 100) * 5.26)


    surcharge = 45


 else:


    amount = 130 + 162.50 + 526 + ((units - 200) * 8.45)


    surcharge = 75


 total = amount + surcharge


 return total

def empty_list(length):


 empty_list = [{} for _ in range(length)]


 return empty_list

def pancake_sort(nums):


    arr_len = len(nums)


    while arr_len > 1:


        mi = nums.index(max(nums[0:arr_len]))


        nums = nums[mi::-1] + nums[mi+1:len(nums)]


        nums = nums[arr_len-1::-1] + nums[arr_len:len(nums)]


        arr_len -= 1


    return nums


if __name__ == "__main__":
    pass
