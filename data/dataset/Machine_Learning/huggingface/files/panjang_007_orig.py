import random
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import json
import joblib
import numpy as np
import pandas as pd
from collections import Counter
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def next_Power_Of_2(n): 


    count = 0; 


    if (n and not(n & (n - 1))): 


        return n   


    while( n != 0): 


        n >>= 1


        count += 1


    return 1 << count;

def rgb_to_hsv(r, g, b):


    r, g, b = r/255.0, g/255.0, b/255.0


    mx = max(r, g, b)


    mn = min(r, g, b)


    df = mx-mn


    if mx == mn:


        h = 0


    elif mx == r:


        h = (60 * ((g-b)/df) + 360) % 360


    elif mx == g:


        h = (60 * ((b-r)/df) + 120) % 360


    elif mx == b:


        h = (60 * ((r-g)/df) + 240) % 360


    if mx == 0:


        s = 0


    else:


        s = (df/mx)*100


    v = mx*100


    return h, s, v

def product_Equal(n): 


    if n < 10: 


        return False


    prodOdd = 1; prodEven = 1


    while n > 0: 


        digit = n % 10


        prodOdd *= digit 


        n = n//10


        if n == 0: 


            break; 


        digit = n % 10


        prodEven *= digit 


        n = n//10


    if prodOdd == prodEven: 


        return True


    return False

import re


def remove_spaces(text):


 return (re.sub(' +',' ',text))

import math 


def sumofFactors(n) : 


    if (n % 2 != 0) : 


        return 0


    res = 1


    for i in range(2, (int)(math.sqrt(n)) + 1) :    


        count = 0


        curr_sum = 1


        curr_term = 1


        while (n % i == 0) : 


            count= count + 1


            n = n // i 


            if (i == 2 and count == 1) : 


                curr_sum = 0


            curr_term = curr_term * i 


            curr_sum = curr_sum + curr_term 


        res = res * curr_sum  


    if (n >= 2) : 


        res = res * (1 + n) 


    return res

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


if __name__ == "__main__":
    pass
