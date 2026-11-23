from collections import Counter
import joblib
from sklearn.ensemble import RandomForestClassifier
import random
from pathlib import Path
from sklearn.preprocessing import StandardScaler
import os
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import math
import sys
import matplotlib.pyplot as plt


import math


import sys


def sd_calc(data):


    n = len(data)


    if n <= 1:


        return 0.0


    mean, sd = avg_calc(data), 0.0


    for el in data:


        sd += (float(el) - mean)**2


    sd = math.sqrt(sd / float(n-1))


    return sd


def avg_calc(ls):


    n, mean = len(ls), 0.0


    if n <= 1:


        return ls[0]


    for el in ls:


        mean = mean + float(el)


    mean = mean / float(n)


    return mean

def remove_even(str1):


 str2 = ''


 for i in range(1, len(str1) + 1):


    if(i % 2 != 0):


        str2 = str2 + str1[i - 1]


 return str2

def sum(a,b): 


    sum = 0


    for i in range (1,min(a,b)): 


        if (a % i == 0 and b % i == 0): 


            sum += i 


    return sum

def centered_hexagonal_number(n):


  return 3 * n * (n - 1) + 1

def average_Even(n) : 


    if (n% 2!= 0) : 


        return ("Invalid Input") 


        return -1  


    sm = 0


    count = 0


    while (n>= 2) : 


        count = count+1


        sm = sm+n 


        n = n-2


    return sm // count

def tuple_to_dict(test_tup):


  res = dict(test_tup[idx : idx + 2] for idx in range(0, len(test_tup), 2))


  return (res)

def counting_sort(my_list):


    max_value = 0


    for i in range(len(my_list)):


        if my_list[i] > max_value:


            max_value = my_list[i]


    buckets = [0] * (max_value + 1)


    for i in my_list:


        buckets[i] += 1


    i = 0


    for j in range(max_value + 1):


         for a in range(buckets[j]):


             my_list[i] = j


             i += 1


    return my_list

def max_len_sub( arr, n): 


	mls=[] 


	max = 0


	for i in range(n): 


		mls.append(1) 


	for i in range(n): 


		for j in range(i): 


			if (abs(arr[i] - arr[j]) <= 1 and mls[i] < mls[j] + 1): 


				mls[i] = mls[j] + 1


	for i in range(n): 


		if (max < mls[i]): 


			max = mls[i] 


	return max


if __name__ == "__main__":
    pass
