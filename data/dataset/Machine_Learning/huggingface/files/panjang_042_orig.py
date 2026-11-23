from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from collections import Counter
from sklearn.pipeline import Pipeline
import math
import random
import joblib


def len_log(list1):


    min=len(list1[0])


    for i in list1:


        if len(i)<min:


            min=len(i)


    return min

def count_Squares(m,n): 


    if (n < m): 


        temp = m 


        m = n 


        n = temp 


    return n * (n + 1) * (3 * m - n + 1) // 6

import math


def surfacearea_cone(r,h):


  l = math.sqrt(r * r + h * h)


  SA = math.pi * r * (r + l)


  return SA

def add_nested_tuples(test_tup1, test_tup2):


  res = tuple(tuple(a + b for a, b in zip(tup1, tup2))


   for tup1, tup2 in zip(test_tup1, test_tup2))


  return (res)

def sum_difference(n):


    sumofsquares = 0


    squareofsum = 0


    for num in range(1, n+1):


        sumofsquares += num * num


        squareofsum += num


    squareofsum = squareofsum ** 2


    return squareofsum - sumofsquares

import math


def area_pentagon(a):


  area=(math.sqrt(5*(5+2*math.sqrt(5)))*pow(a,2))/4.0


  return area

def sort_sublists(list1):


    result = list(map(sorted,list1)) 


    return result

def count_alpha_dig_spl(string):


  alphabets=digits = special = 0


  for i in range(len(string)):


    if(string[i].isalpha()):


        alphabets = alphabets + 1


    elif(string[i].isdigit()):


        digits = digits + 1


    else:


        special = special + 1


  return (alphabets,digits,special)

def same_order(l1, l2):


    common_elements = set(l1) & set(l2)


    l1 = [e for e in l1 if e in common_elements]


    l2 = [e for e in l2 if e in common_elements]


    return l1 == l2

def sorted_dict(dict1):


  sorted_dict = {x: sorted(y) for x, y in dict1.items()}


  return sorted_dict

def min_length_list(input_list):


    min_length = min(len(x) for x in input_list )  


    min_list = min(input_list, key = lambda i: len(i))


    return(min_length, min_list)

M = 100


def maxAverageOfPath(cost, N): 


	dp = [[0 for i in range(N + 1)] for j in range(N + 1)] 


	dp[0][0] = cost[0][0] 


	for i in range(1, N): 


		dp[i][0] = dp[i - 1][0] + cost[i][0] 


	for j in range(1, N): 


		dp[0][j] = dp[0][j - 1] + cost[0][j] 


	for i in range(1, N): 


		for j in range(1, N): 


			dp[i][j] = max(dp[i - 1][j], 


						dp[i][j - 1]) + cost[i][j] 


	return dp[N - 1][N - 1] / (2 * N - 1)


if __name__ == "__main__":
    pass
