from sklearn.preprocessing import StandardScaler
from collections import Counter
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import math
from sklearn.pipeline import Pipeline
import pandas as pd
import json
from sklearn.linear_model import LogisticRegression
import joblib
from sklearn.ensemble import RandomForestClassifier
import numpy as np
import os


def str_to_tuple(test_str):


  res = tuple(map(int, test_str.split(', ')))


  return (res)

def volume_cube(l):


  volume = l * l * l


  return volume

def check_Concat(str1,str2):


    N = len(str1)


    M = len(str2)


    if (N % M != 0):


        return False


    for i in range(N):


        if (str1[i] != str2[i % M]):


            return False         


    return True

def unique_sublists(list1):


    result ={}


    for l in list1: 


        result.setdefault(tuple(l), list()).append(1) 


    for a, b in result.items(): 


        result[a] = sum(b)


    return result

def Sum(N): 


    SumOfPrimeDivisors = [0]*(N + 1)   


    for i in range(2,N + 1) : 


        if (SumOfPrimeDivisors[i] == 0) : 


            for j in range(i,N + 1,i) : 


                SumOfPrimeDivisors[j] += i           


    return SumOfPrimeDivisors[N]

def min_product_tuple(list1):


    result_min = min([abs(x * y) for x, y in list1] )


    return result_min

def count(s,c) : 


    res = 0 


    for i in range(len(s)) : 


        if (s[i] == c): 


            res = res + 1


    return res

def first_odd(nums):


  first_odd = next((el for el in nums if el%2!=0),-1)


  return first_odd

def sum_Square(n) : 


    i = 1 


    while i*i <= n : 


        j = 1


        while (j*j <= n) : 


            if (i*i+j*j == n) : 


                return True


            j = j+1


        i = i+1     


    return False

def square_perimeter(a):


  perimeter=4*a


  return perimeter

def power(a,b):


	if b==0:


		return 1


	elif a==0:


		return 0


	elif b==1:


		return a


	else:


		return a*power(a,b-1)

def max_sum_increasing_subsequence(arr, n): 


	max = 0


	msis = [0 for x in range(n)] 


	for i in range(n): 


		msis[i] = arr[i] 


	for i in range(1, n): 


		for j in range(i): 


			if (arr[i] > arr[j] and


				msis[i] < msis[j] + arr[i]): 


				msis[i] = msis[j] + arr[i] 


	for i in range(n): 


		if max < msis[i]: 


			max = msis[i] 


	return max

def gcd(x, y):


    gcd = 1


    if x % y == 0:


        return y


    for k in range(int(y / 2), 0, -1):


        if x % k == 0 and y % k == 0:


            gcd = k


            break  


    return gcd


if __name__ == "__main__":
    pass
