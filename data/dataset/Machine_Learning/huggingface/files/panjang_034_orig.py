from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
import random
import joblib
from collections import Counter
from pathlib import Path
import math
import numpy as np
from sklearn.preprocessing import StandardScaler


def list_to_float(test_list):


  res = []


  for tup in test_list:


    temp = []


    for ele in tup:


      if ele.isalpha():


        temp.append(ele)


      else:


        temp.append(float(ele))


    res.append((temp[0],temp[1])) 


  return (str(res))

def Repeat(x): 


    _size = len(x) 


    repeated = [] 


    for i in range(_size): 


        k = i + 1


        for j in range(k, _size): 


            if x[i] == x[j] and x[i] not in repeated: 


                repeated.append(x[i]) 


    return repeated

def add_str(test_tup, K):


  res = [ele for sub in test_tup for ele in (sub, K)]


  return (res)

def difference(n) :  


    S = (n*(n + 1))//2;  


    res = S*(S-1);  


    return res;

def _sum(arr):  


    sum=0


    for i in arr: 


        sum = sum + i      


    return(sum)

def check_element(test_tup, check_list):


  res = False


  for ele in check_list:


    if ele in test_tup:


      res = True


      break


  return (res)

def Sort(sub_li): 


    sub_li.sort(key = lambda x: x[1]) 


    return sub_li

def eulerian_num(n, m): 


	if (m >= n or n == 0): 


		return 0 


	if (m == 0): 


		return 1 


	return ((n - m) * eulerian_num(n - 1, m - 1) +(m + 1) * eulerian_num(n - 1, m))

def remove_Occ(s,ch): 


    for i in range(len(s)): 


        if (s[i] == ch): 


            s = s[0 : i] + s[i + 1:] 


            break


    for i in range(len(s) - 1,-1,-1):  


        if (s[i] == ch): 


            s = s[0 : i] + s[i + 1:] 


            break


    return s

def validate(n): 


    for i in range(10): 


        temp = n;  


        count = 0; 


        while (temp): 


            if (temp % 10 == i): 


                count+=1;  


            if (count > i): 


                return False


            temp //= 10; 


    return True


if __name__ == "__main__":
    pass
