from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import math
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
import os
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import sys


def find_Diff(arr,n): 


    arr.sort()  


    count = 0; max_count = 0; min_count = n 


    for i in range(0,(n-1)): 


        if arr[i] == arr[i + 1]: 


            count += 1


            continue


        else: 


            max_count = max(max_count,count) 


            min_count = min(min_count,count) 


            count = 0


    return max_count - min_count

def mutiple_tuple(nums):


    temp = list(nums)


    product = 1 


    for x in temp:


        product *= x


    return product

def median_trapezium(base1,base2,height):


 median = 0.5 * (base1+ base2)


 return median

def check_tuplex(tuplex,tuple1): 


  if tuple1 in tuplex:


    return True


  else:


     return False

import re


def text_match_zero_one(text):


        patterns = 'ab?'


        if re.search(patterns,  text):


                return 'Found a match!'


        else:


                return('Not matched!')

def max_sum_pair_diff_lessthan_K(arr, N, K): 


	arr.sort() 


	dp = [0] * N 


	dp[0] = 0


	for i in range(1, N): 


		dp[i] = dp[i-1] 


		if (arr[i] - arr[i-1] < K): 


			if (i >= 2): 


				dp[i] = max(dp[i], dp[i-2] + arr[i] + arr[i-1]); 


			else: 


				dp[i] = max(dp[i], arr[i] + arr[i-1]); 


	return dp[N - 1]

class Pair(object): 


	def __init__(self, a, b): 


		self.a = a 


		self.b = b 


def max_chain_length(arr, n): 


	max = 0


	mcl = [1 for i in range(n)] 


	for i in range(1, n): 


		for j in range(0, i): 


			if (arr[i].a > arr[j].b and


				mcl[i] < mcl[j] + 1): 


				mcl[i] = mcl[j] + 1


	for i in range(n): 


		if (max < mcl[i]): 


			max = mcl[i] 


	return max

import cmath


def angle_complex(a,b):


  cn=complex(a,b)


  angle=cmath.phase(a+b)


  return angle

import re


def remove_extra_char(text1):


  pattern = re.compile('[\W_]+')


  return (pattern.sub('', text1))

def factorial(start,end): 


    res = 1 


    for i in range(start,end + 1): 


        res *= i      


    return res 


def sum_of_square(n): 


   return int(factorial(n + 1, 2 * n)  /factorial(1, n))


if __name__ == "__main__":
    pass
