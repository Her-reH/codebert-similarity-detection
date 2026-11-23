from sklearn.linear_model import LogisticRegression
import os
import sys
import numpy as np
from sklearn.pipeline import Pipeline
import pandas as pd
import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from pathlib import Path
import random
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt


def max_val(listval):


     max_val = max(i for i in listval if isinstance(i, int)) 


     return(max_val)

def check_value(dict, n):


    result = all(x == n for x in dict.values()) 


    return result

def access_key(ditionary,key):


  return list(ditionary)[key]

def is_Sum_Of_Powers_Of_Two(n): 


    if (n % 2 == 1): 


        return False


    else: 


        return True

def kth_element(arr, n, k):


  for i in range(n):


    for j in range(0, n-i-1):


      if arr[j] > arr[j+1]:


        arr[j], arr[j+1] == arr[j+1], arr[j]


  return arr[k-1]

def merge_dict(d1,d2):


 d = d1.copy()


 d.update(d2)


 return d

def remove_spaces(str1):


  str1 = str1.replace(' ','')


  return str1

def circle_circumference(r):


  perimeter=2*3.1415*r


  return perimeter

def remove_odd(str1):


 str2 = ''


 for i in range(1, len(str1) + 1):


    if(i % 2 == 0):


        str2 = str2 + str1[i - 1]


 return str2

def convert(list): 


    s = [str(i) for i in list] 


    res = int("".join(s))  


    return (res)

def No_of_Triangle(N,K):


    if (N < K):


        return -1;


    else:


        Tri_up = 0;


        Tri_up = ((N - K + 1) *(N - K + 2)) // 2;


        Tri_down = 0;


        Tri_down = ((N - 2 * K + 1) *(N - 2 * K + 2)) // 2;


        return Tri_up + Tri_down;

def sample_nam(sample_names):


  sample_names=list(filter(lambda el:el[0].isupper() and el[1:].islower(),sample_names))


  return len(''.join(sample_names))

import re 


def match(text): 


		pattern = '[A-Z]+[a-z]+$'


		if re.search(pattern, text): 


				return('Yes') 


		else: 


				return('No')

def get_Odd_Occurrence(arr,arr_size):   


    for i in range(0,arr_size): 


        count = 0


        for j in range(0,arr_size): 


            if arr[i] == arr[j]: 


                count+=1     


        if (count % 2 != 0): 


            return arr[i]     


    return -1

def shell_sort(my_list):


    gap = len(my_list) // 2


    while gap > 0:


        for i in range(gap, len(my_list)):


            current_item = my_list[i]


            j = i


            while j >= gap and my_list[j - gap] > current_item:


                my_list[j] = my_list[j - gap]


                j -= gap


            my_list[j] = current_item


        gap //= 2





    return my_list

def max_path_sum(tri, m, n): 


	for i in range(m-1, -1, -1): 


		for j in range(i+1): 


			if (tri[i+1][j] > tri[i+1][j+1]): 


				tri[i][j] += tri[i+1][j] 


			else: 


				tri[i][j] += tri[i+1][j+1] 


	return tri[0][0]


if __name__ == "__main__":
    pass
