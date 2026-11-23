import random
from collections import Counter
from sklearn.neighbors import KNeighborsClassifier
import sys
import joblib
import matplotlib.pyplot as plt
import json
import math


def drop_empty(dict1):


  dict1 = {key:value for (key, value) in dict1.items() if value is not None}


  return dict1

def find_Divisor(x,y):  


    if (x==y): 


        return y 


    return 2

def camel_to_snake(text):


        import re


        str1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text)


        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', str1).lower()

import math   


def min_Operations(A,B):  


    if (A > B): 


        swap(A,B)  


    B = B // math.gcd(A,B);  


    return B - 1

def min_sum_path(A): 


	memo = [None] * len(A) 


	n = len(A) - 1


	for i in range(len(A[n])): 


		memo[i] = A[n][i] 


	for i in range(len(A) - 2, -1,-1): 


		for j in range( len(A[i])): 


			memo[j] = A[i][j] + min(memo[j], 


									memo[j + 1]) 


	return memo[0]

def get_Min_Squares(n):


    if n <= 3:


        return n;


    res = n 


    for x in range(1,n + 1):


        temp = x * x;


        if temp > n:


            break


        else:


            res = min(res,1 + get_Min_Squares(n  - temp)) 


    return res;

import math


def surfacearea_sphere(r):


  surfacearea=4*math.pi*r*r


  return surfacearea

def extract_freq(test_list):


  res = len(list(set(tuple(sorted(sub)) for sub in test_list)))


  return (res)

import re


def change_date_format(dt):


        return re.sub(r'(\d{4})-(\d{1,2})-(\d{1,2})', '\\3-\\2-\\1', dt)


        return change_date_format(dt)

def remove_elements(list1, list2):


    result = [x for x in list1 if x not in list2]


    return result

def nCr(n, r): 


	if (r > n / 2): 


		r = n - r 


	answer = 1 


	for i in range(1, r + 1): 


		answer *= (n - r + i) 


		answer /= i 


	return answer 


def binomial_probability(n, k, p): 


	return (nCr(n, k) * pow(p, k) *	pow(1 - p, n - k))


if __name__ == "__main__":
    pass
