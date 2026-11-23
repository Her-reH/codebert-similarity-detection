import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from pathlib import Path
from sklearn.linear_model import LogisticRegression
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from collections import Counter
import random
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def binomial_coeff(n, k): 


	C = [[0 for j in range(k + 1)] 


			for i in range(n + 1)] 


	for i in range(0, n + 1): 


		for j in range(0, min(i, k) + 1): 


			if (j == 0 or j == i): 


				C[i][j] = 1


			else: 


				C[i][j] = (C[i - 1][j - 1] 


							+ C[i - 1][j]) 


	return C[n][k] 


def lobb_num(n, m): 


	return (((2 * m + 1) *


		binomial_coeff(2 * n, m + n)) 


					/ (m + n + 1))

from array import array


def zero_count(nums):


    n = len(nums)


    n1 = 0


    for x in nums:


        if x == 0:


            n1 += 1


        else:


          None


    return round(n1/n,2)

def check_monthnumber(monthname3):


  if monthname3 =="April" or monthname3== "June" or monthname3== "September" or monthname3== "November":


    return True


  else:


    return False

def is_palindrome(n) : 


	divisor = 1


	while (n / divisor >= 10) : 


		divisor *= 10


	while (n != 0) : 


		leading = n // divisor 


		trailing = n % 10


		if (leading != trailing) : 


			return False


		n = (n % divisor) // 10


		divisor = divisor // 100


	return True


def largest_palindrome(A, n) : 


	A.sort() 


	for i in range(n - 1, -1, -1) : 


		if (is_palindrome(A[i])) : 


			return A[i] 


	return -1

def check_identical(test_list1, test_list2):


  res = test_list1 == test_list2


  return (res)

def smallest_multiple(n):


    if (n<=2):


      return n


    i = n * 2


    factors = [number  for number in range(n, 1, -1) if number * 2 > n]


    while True:


        for a in factors:


            if i % a != 0:


                i += n


                break


            if (a == factors[-1] and i % a == 0):


                return i

def check_Equality(s): 


    return (ord(s[0]) == ord(s[len(s) - 1])); 


def count_Substring_With_Equal_Ends(s): 


    result = 0; 


    n = len(s); 


    for i in range(n): 


        for j in range(1,n-i+1):  


            if (check_Equality(s[i:i+j])): 


                result+=1; 


    return result;

def word_len(s): 


    s = s.split(' ')   


    for word in s:    


        if len(word)%2!=0: 


            return True  


        else:


          return False

def first_repeated_char(str1):


  for index,c in enumerate(str1):


    if str1[:index+1].count(c) > 1:


      return c 


  return "None"

from sys import maxsize 


def max_sub_array_sum(a,size): 


	max_so_far = -maxsize - 1


	max_ending_here = 0


	start = 0


	end = 0


	s = 0


	for i in range(0,size): 


		max_ending_here += a[i] 


		if max_so_far < max_ending_here: 


			max_so_far = max_ending_here 


			start = s 


			end = i 


		if max_ending_here < 0: 


			max_ending_here = 0


			s = i+1


	return (end - start + 1)


if __name__ == "__main__":
    pass
