import sys
import joblib
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import os
from sklearn.linear_model import LogisticRegression
from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier


def replace_char(str1,ch,newch):


 str2 = str1.replace(ch, newch)


 return str2

import math


def tn_gp(a,n,r):


  tn = a * (math.pow(r, n - 1))


  return tn

def div_of_nums(nums,m,n):


 result = list(filter(lambda x: (x % m == 0 or x % n == 0), nums)) 


 return result

def max_length_list(input_list):


    max_length = max(len(x) for x in input_list )   


    max_list = max(input_list, key = lambda i: len(i))    


    return(max_length, max_list)

def max_of_three(num1,num2,num3): 


    if (num1 >= num2) and (num1 >= num3):


       lnum = num1


    elif (num2 >= num1) and (num2 >= num3):


       lnum = num2


    else:


       lnum = num3


    return lnum

def floor_Min(A,B,N):


    x = max(B - 1,N)


    return (A*x) // B

def dog_age(h_age):


 if h_age < 0:


 	exit()


 elif h_age <= 2:


	 d_age = h_age * 10.5


 else:


	 d_age = 21 + (h_age - 2)*4


 return d_age

import heapq


def larg_nnum(list1,n):


 largest=heapq.nlargest(n,list1)


 return largest

def check_greater(arr, number):


  arr.sort()


  if number > arr[-1]:


    return ('Yes, the entered number is greater than those in the array')


  else:


    return ('No, entered number is less than those in the array')

def round_and_sum(list1):


  lenght=len(list1)


  round_and_sum=sum(list(map(round,list1))* lenght)


  return round_and_sum

def remove_empty(tuple1): #L = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')]


   tuple1 = [t for t in tuple1 if t]


   return tuple1

def check_isosceles(x,y,z):


  if x==y or y==z or z==x:


	   return True


  else:


     return False

def count_Pairs(arr,n): 


    cnt = 0; 


    for i in range(n): 


        for j in range(i + 1,n): 


            if (arr[i] != arr[j]): 


                cnt += 1; 


    return cnt;

def palindrome_lambda(texts):


  result = list(filter(lambda x: (x == "".join(reversed(x))), texts))


  return result

def max_product(arr, n ): 


	mpis =[0] * (n) 


	for i in range(n): 


		mpis[i] = arr[i] 


	for i in range(1, n): 


		for j in range(i): 


			if (arr[i] > arr[j] and


					mpis[i] < (mpis[j] * arr[i])): 


						mpis[i] = mpis[j] * arr[i] 


	return max(mpis)

def word_len(s): 


    s = s.split(' ')   


    for word in s:    


        if len(word)%2==0: 


            return True  


        else:


          return False

import collections as ct


def merge_dictionaries(dict1,dict2):


    merged_dict = dict(ct.ChainMap({}, dict1, dict2))


    return merged_dict

from itertools import groupby


def pack_consecutive_duplicates(list1):


    return [list(group) for key, group in groupby(list1)]


if __name__ == "__main__":
    pass
