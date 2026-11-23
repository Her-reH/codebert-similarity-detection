import json
import numpy as np
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys


def answer(L,R): 


    if (2 * L <= R): 


        return (L ,2*L)


    else: 


        return (-1)

def sort_sublists(input_list):


    result = [sorted(x, key = lambda x:x[0]) for x in input_list] 


    return result

def flatten(test_tuple): 


	for tup in test_tuple: 


		if isinstance(tup, tuple): 


			yield from flatten(tup) 


		else: 


			yield tup 


def count_element_freq(test_tuple):


  res = {}


  for ele in flatten(test_tuple):


    if ele not in res:


      res[ele] = 0


    res[ele] += 1


  return (res)

def max_sum_increasing_subseq(a, n, index, k):


	dp = [[0 for i in range(n)] 


			for i in range(n)]


	for i in range(n):


		if a[i] > a[0]:


			dp[0][i] = a[i] + a[0]


		else:


			dp[0][i] = a[i]


	for i in range(1, n):


		for j in range(n):


			if a[j] > a[i] and j > i:


				if dp[i - 1][i] + a[j] > dp[i - 1][j]:


					dp[i][j] = dp[i - 1][i] + a[j]


				else:


					dp[i][j] = dp[i - 1][j]


			else:


				dp[i][j] = dp[i - 1][j]


	return dp[index][k]

import re


def split_list(text):


  return (re.findall('[A-Z][^A-Z]*', text))

def re_arrange_array(arr, n):


  j=0


  for i in range(0, n):


    if (arr[i] < 0):


      temp = arr[i]


      arr[i] = arr[j]


      arr[j] = temp


      j = j + 1


  return arr

def are_Rotations(string1,string2): 


    size1 = len(string1) 


    size2 = len(string2) 


    temp = '' 


    if size1 != size2: 


        return False


    temp = string1 + string1 


    if (temp.count(string2)> 0): 


        return True


    else: 


        return False


if __name__ == "__main__":
    pass
