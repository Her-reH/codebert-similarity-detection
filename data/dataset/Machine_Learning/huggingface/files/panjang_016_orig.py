import sys
from collections import Counter
from sklearn.pipeline import Pipeline
import os
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pandas as pd
import json
from sklearn.neighbors import KNeighborsClassifier
import math


import re


def text_match_string(text):


        patterns = '^\w+'


        if re.search(patterns,  text):


                return 'Found a match!'


        else:


                return 'Not matched!'

def pair_OR_Sum(arr,n) : 


    ans = 0 


    for i in range(0,n) :    


        for j in range(i + 1,n) :   


            ans = ans + (arr[i] ^ arr[j])          


    return ans

def noprofit_noloss(actual_cost,sale_amount): 


  if(sale_amount == actual_cost):


    return True


  else:


    return False

def largest_subset(a, n):


	dp = [0 for i in range(n)]


	dp[n - 1] = 1; 


	for i in range(n - 2, -1, -1):


		mxm = 0;


		for j in range(i + 1, n):


			if a[j] % a[i] == 0 or a[i] % a[j] == 0:


				mxm = max(mxm, dp[j])


		dp[i] = 1 + mxm


	return max(dp)

def multi_list(rownum,colnum):


  multi_list = [[0 for col in range(colnum)] for row in range(rownum)]


  for row in range(rownum):


    for col in range(colnum):


        multi_list[row][col]= row*col


  return multi_list

def repeat_tuples(test_tup, N):


  res = ((test_tup, ) * N)


  return (res)

def all_Bits_Set_In_The_Given_Range(n,l,r): 


    num = ((1 << r) - 1) ^ ((1 << (l - 1)) - 1) 


    new_num = n & num 


    if (num == new_num): 


        return True


    return False

def jacobsthal_lucas(n): 


	dp=[0] * (n + 1) 


	dp[0] = 2


	dp[1] = 1


	for i in range(2, n+1): 


		dp[i] = dp[i - 1] + 2 * dp[i - 2]; 


	return dp[n]

def is_Power_Of_Two (x): 


    return x and (not(x & (x - 1))) 


def differ_At_One_Bit_Pos(a,b): 


    return is_Power_Of_Two(a ^ b)

def is_Perfect_Square(n) :


    i = 1


    while (i * i<= n):


        if ((n % i == 0) and (n / i == i)):


            return True     


        i = i + 1


    return False

def count_Odd_Squares(n,m): 


    return int(m**0.5) - int((n-1)**0.5)

def binary_to_integer(test_tup):


  res = int("".join(str(ele) for ele in test_tup), 2)


  return (str(res))

def Seq_Linear(seq_nums):


  seq_nums = [seq_nums[x] - seq_nums[x-1] for x in range(1, len(seq_nums))]


  if len(set(seq_nums)) == 1: 


    return "Linear Sequence"


  else:


    return "Non Linear Sequence"


if __name__ == "__main__":
    pass
