from sklearn.linear_model import LogisticRegression
import json
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
import joblib
import pandas as pd
import os
from sklearn.pipeline import Pipeline


def sum_of_alternates(test_tuple):


  sum1 = 0


  sum2 = 0


  for idx, ele in enumerate(test_tuple):


    if idx % 2:


      sum1 += ele


    else:


      sum2 += ele


  return ((sum1),(sum2))

def rev(num):    


    rev_num = 0


    while (num > 0):  


        rev_num = (rev_num * 10 + num % 10) 


        num = num // 10  


    return rev_num  


def check(n):    


    return (2 * rev(n) == n + 1)

def int_to_roman( num):


        val = [1000, 900, 500, 400,100, 90, 50, 40,10, 9, 5, 4,1]


        syb = ["M", "CM", "D", "CD","C", "XC", "L", "XL","X", "IX", "V", "IV","I"]


        roman_num = ''


        i = 0


        while  num > 0:


            for _ in range(num // val[i]):


                roman_num += syb[i]


                num -= val[i]


            i += 1


        return roman_num

def find_longest_repeating_subseq(str): 


	n = len(str) 


	dp = [[0 for k in range(n+1)] for l in range(n+1)] 


	for i in range(1, n+1): 


		for j in range(1, n+1): 


			if (str[i-1] == str[j-1] and i != j): 


				dp[i][j] = 1 + dp[i-1][j-1] 


			else: 


				dp[i][j] = max(dp[i][j-1], dp[i-1][j]) 


	return dp[n][n]

def neg_count(list):


  neg_count= 0


  for num in list: 


    if num <= 0: 


      neg_count += 1


  return neg_count

def count_no (A,N,L,R): 


    count = 0


    for i in range (L,R + 1): 


        if (i % A != 0): 


            count += 1


        if (count == N): 


            break


    return (i)

def Convert(string): 


    li = list(string.split(" ")) 


    return li

def find_Extra(arr1,arr2,n) : 


    for i in range(0, n) : 


        if (arr1[i] != arr2[i]) : 


            return i 


    return n

def find_peak_util(arr, low, high, n): 


	mid = low + (high - low)/2


	mid = int(mid) 


	if ((mid == 0 or arr[mid - 1] <= arr[mid]) and


		(mid == n - 1 or arr[mid + 1] <= arr[mid])): 


		return mid 


	elif (mid > 0 and arr[mid - 1] > arr[mid]): 


		return find_peak_util(arr, low, (mid - 1), n) 


	else: 


		return find_peak_util(arr, (mid + 1), high, n) 


def find_peak(arr, n): 


	return find_peak_util(arr, 0, n - 1, n)


if __name__ == "__main__":
    pass
