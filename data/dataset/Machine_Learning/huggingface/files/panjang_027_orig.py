from sklearn.pipeline import Pipeline
import random
import sys
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
import json
from collections import Counter
import numpy as np
import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


import sys 





def find_closet(A, B, C, p, q, r): 


	diff = sys.maxsize 


	res_i = 0


	res_j = 0


	res_k = 0


	i = 0


	j = 0


	k = 0


	while(i < p and j < q and k < r): 


		minimum = min(A[i], min(B[j], C[k])) 


		maximum = max(A[i], max(B[j], C[k])); 


		if maximum-minimum < diff: 


			res_i = i 


			res_j = j 


			res_k = k 


			diff = maximum - minimum; 


		if diff == 0: 


			break


		if A[i] == minimum: 


			i = i+1


		elif B[j] == minimum: 


			j = j+1


		else: 


			k = k+1


	return A[res_i],B[res_j],C[res_k]

def get_inv_count(arr, n): 


	inv_count = 0


	for i in range(n): 


		for j in range(i + 1, n): 


			if (arr[i] > arr[j]): 


				inv_count += 1


	return inv_count

import math 


def first_Digit(n) : 


    fact = 1


    for i in range(2,n + 1) : 


        fact = fact * i 


        while (fact % 10 == 0) :  


            fact = int(fact / 10) 


    while (fact >= 10) : 


        fact = int(fact / 10) 


    return math.floor(fact)

def first_even(nums):


    first_even = next((el for el in nums if el%2==0),-1)


    return first_even

def get_max_sum (n):


	res = list()


	res.append(0)


	res.append(1)


	i = 2


	while i<n + 1:


		res.append(max(i, (res[int(i / 2)] 


						+ res[int(i / 3)] +


							res[int(i / 4)]


						+ res[int(i / 5)])))


		i = i + 1


	return res[n]

def filter_oddnumbers(nums):


 odd_nums = list(filter(lambda x: x%2 != 0, nums))


 return odd_nums

def Check_Solution(a,b,c): 


    if (a == c): 


        return ("Yes"); 


    else: 


        return ("No");

def highest_Power_of_2(n): 


    res = 0; 


    for i in range(n, 0, -1):  


        if ((i & (i - 1)) == 0): 


            res = i; 


            break;      


    return res;

def zip_tuples(test_tup1, test_tup2):


  res = []


  for i, j in enumerate(test_tup1):


    res.append((j, test_tup2[i % len(test_tup2)])) 


  return (res)

def gcd(p,q):


    while q != 0:


        p, q = q,p%q


    return p


def is_coprime(x,y):


    return gcd(x,y) == 1

def find_longest_conseq_subseq(arr, n): 


	ans = 0


	count = 0


	arr.sort() 


	v = [] 


	v.append(arr[0]) 


	for i in range(1, n): 


		if (arr[i] != arr[i - 1]): 


			v.append(arr[i]) 


	for i in range(len(v)): 


		if (i > 0 and v[i] == v[i - 1] + 1): 


			count += 1


		else: 


			count = 1


		ans = max(ans, count) 


	return ans


if __name__ == "__main__":
    pass
