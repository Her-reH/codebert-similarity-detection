from sklearn.pipeline import Pipeline
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path
import sys
import os
import math
import numpy as np
from sklearn.neighbors import KNeighborsClassifier


def perfect_squares(a, b):


    lists=[]


    for i in range (a,b+1):


        j = 1;


        while j*j <= i:


            if j*j == i:


                 lists.append(i)  


            j = j+1


        i = i+1


    return lists

def compute_Last_Digit(A,B): 


    variable = 1


    if (A == B): 


        return 1


    elif ((B - A) >= 5):  


        return 0


    else:   


        for i in range(A + 1,B + 1): 


            variable = (variable * (i % 10)) % 10


        return variable % 10

def decimal_to_Octal(deciNum):


    octalNum = 0


    countval = 1;


    dNo = deciNum;


    while (deciNum!= 0):


        remainder= deciNum % 8;


        octalNum+= remainder*countval;


        countval= countval*10;


        deciNum //= 8; 


    return (octalNum)

def string_to_list(string): 


    lst = list(string.split(" ")) 


    return lst

def Check_Solution(a,b,c): 


    if (2*b*b == 9*a*c): 


        return ("Yes"); 


    else: 


        return ("No");

def max_Product(arr): 


    arr_len = len(arr) 


    if (arr_len < 2): 


        return ("No pairs exists")           


    x = arr[0]; y = arr[1]      


    for i in range(0,arr_len): 


        for j in range(i + 1,arr_len): 


            if (arr[i] * arr[j] > x * y): 


                x = arr[i]; y = arr[j] 


    return x,y

def armstrong_number(number):


 sum = 0


 times = 0


 temp = number


 while temp > 0:


           times = times + 1


           temp = temp // 10


 temp = number


 while temp > 0:


           reminder = temp % 10


           sum = sum + (reminder ** times)


           temp //= 10


 if number == sum:


           return True


 else:


           return False

def parabola_directrix(a, b, c): 


  directrix=((int)(c - ((b * b) + 1) * 4 * a ))


  return directrix

import re 


regex = '''^(25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)\.( 


			25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)\.( 


			25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)\.( 


			25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)$'''


def check_IP(Ip): 


	if(re.search(regex, Ip)): 


		return ("Valid IP address") 


	else: 


		return ("Invalid IP address")

def sum_negativenum(nums):


  sum_negativenum = list(filter(lambda nums:nums<0,nums))


  return sum(sum_negativenum)

def sort_dict_item(test_dict):


  res = {key: test_dict[key] for key in sorted(test_dict.keys(), key = lambda ele: ele[1] * ele[0])}


  return  (res)

import re


def text_match_three(text):


        patterns = 'ab{3}?'


        if re.search(patterns,  text):


                return 'Found a match!'


        else:


                return('Not matched!')


if __name__ == "__main__":
    pass
