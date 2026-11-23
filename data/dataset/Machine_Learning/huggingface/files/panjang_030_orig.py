from sklearn.pipeline import Pipeline
from pathlib import Path
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.linear_model import LogisticRegression
import os
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier


def count_bidirectional(test_list):


  res = 0


  for idx in range(0, len(test_list)):


    for iidx in range(idx + 1, len(test_list)):


      if test_list[iidx][0] == test_list[idx][1] and test_list[idx][1] == test_list[iidx][0]:


        res += 1


  return (str(res))

import re


def end_num(string):


    text = re.compile(r".*[0-9]$")


    if text.match(string):


        return True


    else:


        return False

def find_platform(arr, dep, n): 


    arr.sort() 


    dep.sort() 


    plat_needed = 1


    result = 1


    i = 1


    j = 0


    while (i < n and j < n): 


        if (arr[i] <= dep[j]):           


            plat_needed+= 1


            i+= 1


        elif (arr[i] > dep[j]):           


            plat_needed-= 1


            j+= 1


        if (plat_needed > result):  


            result = plat_needed           


    return result

def multiply_int(x, y):


    if y < 0:


        return -multiply_int(x, -y)


    elif y == 0:


        return 0


    elif y == 1:


        return x


    else:


        return x + multiply_int(x, y - 1)

import math 


def get_Pos_Of_Right_most_Set_Bit(n): 


    return int(math.log2(n&-n)+1)   


def set_Right_most_Unset_Bit(n): 


    if (n == 0): 


        return 1


    if ((n & (n + 1)) == 0):     


        return n 


    pos = get_Pos_Of_Right_most_Set_Bit(~n)      


    return ((1 << (pos - 1)) | n)

def concatenate_elements(list):


  ans = ' '


  for i in list:


    ans = ans+ ' '+i


  return (ans)

def permutation_coefficient(n, k): 


	P = [[0 for i in range(k + 1)] 


			for j in range(n + 1)] 


	for i in range(n + 1): 


		for j in range(min(i, k) + 1): 


			if (j == 0): 


				P[i][j] = 1


			else: 


				P[i][j] = P[i - 1][j] + ( 


						j * P[i - 1][j - 1]) 


			if (j < k): 


				P[i][j + 1] = 0


	return P[n][k]

def check_subset(list1,list2): 


    return all(map(list1.__contains__,list2))

def find_Points(l1,r1,l2,r2): 


    x = min(l1,l2) if (l1 != l2) else -1


    y = max(r1,r2) if (r1 != r2) else -1


    return (x,y)

def test_distinct(data):


  if len(data) == len(set(data)):


    return True


  else:


    return False;

import re


def change_date_format(dt):


        return re.sub(r'(\d{4})-(\d{1,2})-(\d{1,2})', '\\3-\\2-\\1', dt)

def check_Even_Parity(x): 


    parity = 0


    while (x != 0): 


        x = x & (x - 1) 


        parity += 1


    if (parity % 2 == 0): 


        return True


    else: 


        return False


if __name__ == "__main__":
    pass
