import math
from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
import os
import random
import json
import sys
import numpy as np
from sklearn.linear_model import LogisticRegression
import joblib


def string_list_to_tuple(str1):


    result = tuple(x for x in str1 if not x.isspace()) 


    return result

def max_profit(price, k):


    n = len(price)


    final_profit = [[None for x in range(n)] for y in range(k + 1)]


    for i in range(k + 1):


        for j in range(n):


            if i == 0 or j == 0:


                final_profit[i][j] = 0


            else:


                max_so_far = 0


                for x in range(j):


                    curr_price = price[j] - price[x] + final_profit[i-1][x]


                    if max_so_far < curr_price:


                        max_so_far = curr_price


                final_profit[i][j] = max(final_profit[i][j-1], max_so_far)


    return final_profit[k][n-1]

import heapq


def cheap_items(items,n):


  cheap_items = heapq.nsmallest(n, items, key=lambda s: s['price'])


  return cheap_items

import re  


def remove(list): 


    pattern = '[0-9]'


    list = [re.sub(pattern, '', i) for i in list] 


    return list

def sort_String(str) : 


    str = ''.join(sorted(str)) 


    return (str)

def dict_filter(dict,n):


 result = {key:value for (key, value) in dict.items() if value >=n}


 return result

def max_sum_subseq(A):


    n = len(A)


    if n == 1:


        return A[0]


    look_up = [None] * n


    look_up[0] = A[0]


    look_up[1] = max(A[0], A[1])


    for i in range(2, n):


        look_up[i] = max(look_up[i - 1], look_up[i - 2] + A[i])


        look_up[i] = max(look_up[i], A[i])


    return look_up[n - 1]

def first_Digit(n) :  


    while n >= 10:  


        n = n / 10; 


    return int(n)

def longest_common_subsequence(X, Y, m, n): 


    if m == 0 or n == 0: 


       return 0 


    elif X[m-1] == Y[n-1]: 


       return 1 + longest_common_subsequence(X, Y, m-1, n-1) 


    else: 


       return max(longest_common_subsequence(X, Y, m, n-1), longest_common_subsequence(X, Y, m-1, n))

def modular_sum(arr, n, m): 


	if (n > m): 


		return True


	DP = [False for i in range(m)] 


	for i in range(n): 


		if (DP[0]): 


			return True


		temp = [False for i in range(m)] 


		for j in range(m): 


			if (DP[j] == True): 


				if (DP[(j + arr[i]) % m] == False): 


					temp[(j + arr[i]) % m] = True


		for j in range(m): 


			if (temp[j]): 


				DP[j] = True


		DP[arr[i] % m] = True


	return DP[0]


if __name__ == "__main__":
    pass
