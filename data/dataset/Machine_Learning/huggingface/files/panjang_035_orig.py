from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from pathlib import Path
import math
import os
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
import json


import math


def volume_tetrahedron(num):


	volume = (num ** 3 / (6 * math.sqrt(2)))	


	return round(volume, 2)

def sum_num(numbers):


    total = 0


    for x in numbers:


        total += x


    return total/len(numbers)

def and_tuples(test_tup1, test_tup2):


  res = tuple(ele1 & ele2 for ele1, ele2 in zip(test_tup1, test_tup2))


  return (res)

def my_dict(dict1):


  if bool(dict1):


     return False


  else:


     return True

def lcs_of_three(X, Y, Z, m, n, o): 


	L = [[[0 for i in range(o+1)] for j in range(n+1)] 


		for k in range(m+1)] 


	for i in range(m+1): 


		for j in range(n+1): 


			for k in range(o+1): 


				if (i == 0 or j == 0 or k == 0): 


					L[i][j][k] = 0


				elif (X[i-1] == Y[j-1] and


					X[i-1] == Z[k-1]): 


					L[i][j][k] = L[i-1][j-1][k-1] + 1


				else: 


					L[i][j][k] = max(max(L[i-1][j][k], 


					L[i][j-1][k]), 


									L[i][j][k-1]) 


	return L[m][n][o]

def max_product(arr): 


    arr_len = len(arr) 


    if (arr_len < 2): 


        return None     


    x = arr[0]; y = arr[1]    


    for i in range(0, arr_len): 


        for j in range(i + 1, arr_len): 


            if (arr[i] * arr[j] > x * y): 


                x = arr[i]; y = arr[j] 


    return x,y

def lateralsuface_cylinder(r,h):


  lateralsurface= 2*3.1415*r*h


  return lateralsurface

import re


def text_match_wordz_middle(text):


        patterns = '\Bz\B'


        if re.search(patterns,  text):


                return 'Found a match!'


        else:


                return('Not matched!')

def find_triplet_array(A, arr_size, sum): 


	for i in range( 0, arr_size-2): 


		for j in range(i + 1, arr_size-1): 


			for k in range(j + 1, arr_size): 


				if A[i] + A[j] + A[k] == sum: 


					return  A[i],A[j],A[k] 


					return True


	return False

def split_two_parts(list1, L):


    return list1[:L], list1[L:]

def bell_Number(n): 


    bell = [[0 for i in range(n+1)] for j in range(n+1)] 


    bell[0][0] = 1


    for i in range(1, n+1):


        bell[i][0] = bell[i-1][i-1]


        for j in range(1, i+1): 


            bell[i][j] = bell[i-1][j-1] + bell[i][j-1] 


    return bell[n][0]

def get_noOfways(n):


    if (n == 0):


        return 0;


    if (n == 1):


        return 1; 


    return get_noOfways(n - 1) + get_noOfways(n - 2);

import re


def remove_uppercase(str1):


  remove_upper = lambda text: re.sub('[A-Z]', '', text)


  result =  remove_upper(str1)


  return (result)

def extract_min_max(test_tup, K):


  res = []


  test_tup = list(test_tup)


  temp = sorted(test_tup)


  for idx, val in enumerate(temp):


    if idx < K or idx >= len(temp) - K:


      res.append(val)


  res = tuple(res)


  return (res)

def nCr_mod_p(n, r, p): 


	if (r > n- r): 


		r = n - r 


	C = [0 for i in range(r + 1)] 


	C[0] = 1 


	for i in range(1, n + 1): 


		for j in range(min(i, r), 0, -1): 


			C[j] = (C[j] + C[j-1]) % p 


	return C[r]


if __name__ == "__main__":
    pass
