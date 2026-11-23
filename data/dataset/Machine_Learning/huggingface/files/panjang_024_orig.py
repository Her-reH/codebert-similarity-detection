import joblib
import sys
import numpy as np
import pandas as pd
from collections import Counter
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import random
import json
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline


def find_Min_Diff(arr,n): 


    arr = sorted(arr) 


    diff = 10**20 


    for i in range(n-1): 


        if arr[i+1] - arr[i] < diff: 


            diff = arr[i+1] - arr[i]  


    return diff

from math import tan, pi


def perimeter_polygon(s,l):


  perimeter = s*l


  return perimeter

def extract_missing(test_list, strt_val, stop_val):


  res = []


  for sub in test_list:


    if sub[0] > strt_val:


      res.append((strt_val, sub[0]))


      strt_val = sub[1]


    if strt_val < stop_val:


      res.append((strt_val, stop_val))


  return (res)

def even_Power_Sum(n): 


    sum = 0; 


    for i in range(1,n + 1): 


        j = 2*i; 


        sum = sum + (j*j*j*j); 


    return sum;

def number_ctr(str):


      number_ctr= 0


      for i in range(len(str)):


          if str[i] >= '0' and str[i] <= '9': number_ctr += 1     


      return  number_ctr

import math  


def next_Perfect_Square(N): 


    nextN = math.floor(math.sqrt(N)) + 1


    return nextN * nextN

def maximum_segments(n, a, b, c) : 


	dp = [-1] * (n + 10) 


	dp[0] = 0


	for i in range(0, n) : 


		if (dp[i] != -1) : 


			if(i + a <= n ): 


				dp[i + a] = max(dp[i] + 1, 


							dp[i + a]) 


			if(i + b <= n ): 


				dp[i + b] = max(dp[i] + 1, 


							dp[i + b]) 


			if(i + c <= n ): 


				dp[i + c] = max(dp[i] + 1, 


							dp[i + c]) 


	return dp[n]

def diff_consecutivenums(nums):


    result = [b-a for a, b in zip(nums[:-1], nums[1:])]


    return result

def max_length(list1):


    max_length = max(len(x) for x in  list1 )  


    max_list = max((x) for x in   list1)


    return(max_length, max_list)

from operator import eq


def count_same_pair(nums1, nums2):


    result = sum(map(eq, nums1, nums2))


    return result


if __name__ == "__main__":
    pass
