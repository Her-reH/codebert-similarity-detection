from sklearn.model_selection import train_test_split
import random
from sklearn.neighbors import KNeighborsClassifier
import sys
import joblib
from sklearn.preprocessing import StandardScaler
import os
import json
from sklearn.ensemble import RandomForestClassifier
from pathlib import Path


def binomial_coeffi(n, k): 


	if (k == 0 or k == n): 


		return 1


	return (binomial_coeffi(n - 1, k - 1) 


		+ binomial_coeffi(n - 1, k)) 


def rencontres_number(n, m): 


	if (n == 0 and m == 0): 


		return 1


	if (n == 1 and m == 0): 


		return 0


	if (m == 0): 


		return ((n - 1) * (rencontres_number(n - 1, 0)+ rencontres_number(n - 2, 0))) 


	return (binomial_coeffi(n, m) * rencontres_number(n - m, 0))

def set_to_tuple(s):


  t = tuple(sorted(s))


  return (t)

import math as mt 


def get_Position(a,n,m): 


    for i in range(n): 


        a[i] = (a[i] // m + (a[i] % m != 0))  


    result,maxx = -1,-1


    for i in range(n - 1,-1,-1): 


        if (maxx < a[i]): 


            maxx = a[i] 


            result = i 


    return result + 1

def set_left_most_unset_bit(n): 


    if not (n & (n + 1)): 


        return n 


    pos, temp, count = 0, n, 0 


    while temp: 


        if not (temp & 1): 


            pos = count      


        count += 1; temp>>=1


    return (n | (1 << (pos)))

import math 


def divSum(n): 


    sum = 1; 


    i = 2; 


    while(i * i <= n): 


        if (n % i == 0): 


            sum = (sum + i +math.floor(n / i)); 


        i += 1; 


    return sum; 


def areEquivalent(num1,num2): 


    return divSum(num1) == divSum(num2);

def first_Repeated_Char(str): 


    h = {}


    for ch in str:


        if ch in h: 


            return ch;


        else: 


            h[ch] = 0


    return '\0'

def tuple_intersection(test_list1, test_list2):


  res = set([tuple(sorted(ele)) for ele in test_list1]) & set([tuple(sorted(ele)) for ele in test_list2])


  return (res)

def magic_square_test(my_matrix):


    iSize = len(my_matrix[0])


    sum_list = []


    sum_list.extend([sum (lines) for lines in my_matrix])   


    for col in range(iSize):


        sum_list.append(sum(row[col] for row in my_matrix))


    result1 = 0


    for i in range(0,iSize):


        result1 +=my_matrix[i][i]


    sum_list.append(result1)      


    result2 = 0


    for i in range(iSize-1,-1,-1):


        result2 +=my_matrix[i][i]


    sum_list.append(result2)


    if len(set(sum_list))>1:


        return False


    return True

def maximum_product(nums):


    import heapq


    a, b = heapq.nlargest(3, nums), heapq.nsmallest(2, nums)


    return max(a[0] * a[1] * a[2], a[0] * b[0] * b[1])


if __name__ == "__main__":
    pass
