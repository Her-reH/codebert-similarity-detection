import os
from sklearn.neighbors import KNeighborsClassifier
import numpy as np
import random
import joblib
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt
import json
import math
from pathlib import Path
from collections import Counter
from sklearn.pipeline import Pipeline


import math


def wind_chill(v,t):


 windchill = 13.12 + 0.6215*t -  11.37*math.pow(v, 0.16) + 0.3965*t*math.pow(v, 0.16)


 return int(round(windchill, 0))

def find_Min_Swaps(arr,n) : 


    noOfZeroes = [0] * n 


    count = 0 


    noOfZeroes[n - 1] = 1 - arr[n - 1] 


    for i in range(n-2,-1,-1) : 


        noOfZeroes[i] = noOfZeroes[i + 1] 


        if (arr[i] == 0) : 


            noOfZeroes[i] = noOfZeroes[i] + 1


    for i in range(0,n) : 


        if (arr[i] == 1) : 


            count = count + noOfZeroes[i] 


    return count

def rearrange_bigger(n):


    nums = list(str(n))


    for i in range(len(nums)-2,-1,-1):


        if nums[i] < nums[i+1]:


            z = nums[i:]


            y = min(filter(lambda x: x > z[0], z))


            z.remove(y)


            z.sort()


            nums[i:] = [y] + z


            return int("".join(nums))


    return False

def super_seq(X, Y, m, n):


	if (not m):


		return n


	if (not n):


		return m


	if (X[m - 1] == Y[n - 1]):


		return 1 + super_seq(X, Y, m - 1, n - 1)


	return 1 + min(super_seq(X, Y, m - 1, n),	super_seq(X, Y, m, n - 1))

def area_trapezium(base1,base2,height):


 area = 0.5 * (base1 + base2) * height


 return area

def Total_Hamming_Distance(n):   


    i = 1


    sum = 0


    while (n // i > 0):  


        sum = sum + n // i  


        i = i * 2     


    return sum

def check_isosceles(x,y,z):


  if x!=y & y!=z & z!=x:


	   return True


  else:


     return False

def check_k_elements(test_list, K):


  res = True


  for tup in test_list:


    for ele in tup:


      if ele != K:


        res = False


  return (res)

import math 


def count_Divisors(n) : 


    count = 0


    for i in range(1, (int)(math.sqrt(n)) + 2) : 


        if (n % i == 0) : 


            if( n // i == i) : 


                count = count + 1


            else : 


                count = count + 2


    if (count % 2 == 0) : 


        return ("Even") 


    else : 


        return ("Odd")

def first_non_repeating_character(str1):


  char_order = []


  ctr = {}


  for c in str1:


    if c in ctr:


      ctr[c] += 1


    else:


      ctr[c] = 1 


      char_order.append(c)


  for c in char_order:


    if ctr[c] == 1:


      return c


  return None


if __name__ == "__main__":
    pass
