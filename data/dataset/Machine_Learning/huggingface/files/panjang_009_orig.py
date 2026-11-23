import joblib
import sys
import math
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import json


import math


def volume_sphere(r):


  volume=(4/3)*math.pi*r*r*r


  return volume

def count_X(tup, x): 


    count = 0


    for ele in tup: 


        if (ele == x): 


            count = count + 1


    return count

def fifth_Power_Sum(n) : 


    sm = 0 


    for i in range(1,n+1) : 


        sm = sm + (i*i*i*i*i) 


    return sm

def is_num_keith(x): 


	terms = [] 


	temp = x 


	n = 0 


	while (temp > 0): 


		terms.append(temp % 10) 


		temp = int(temp / 10) 


		n+=1 


	terms.reverse() 


	next_term = 0 


	i = n 


	while (next_term < x): 


		next_term = 0 


		for j in range(1,n+1): 


			next_term += terms[i - j] 


		terms.append(next_term) 


		i+=1 


	return (next_term == x)

def extract_nth_element(list1, n):


    result = [x[n] for x in list1]


    return result

def convert_list_dictionary(l1, l2, l3):


     result = [{x: {y: z}} for (x, y, z) in zip(l1, l2, l3)]


     return result

def tuple_str_int(test_str):


  res = tuple(int(num) for num in test_str.replace('(', '').replace(')', '').replace('...', '').split(', '))


  return (res)

def test_three_equal(x,y,z):


  result= set([x,y,z])


  if len(result)==3:


    return 0


  else:


    return (4-len(result))

import re


def fill_spaces(text):


  return (re.sub("[ ,.]", ":", text))

def find_Parity(x): 


    y = x ^ (x >> 1); 


    y = y ^ (y >> 2); 


    y = y ^ (y >> 4); 


    y = y ^ (y >> 8); 


    y = y ^ (y >> 16); 


    if (y & 1): 


        return ("Odd Parity"); 


    return ("Even Parity");

def is_Word_Present(sentence,word): 


    s = sentence.split(" ") 


    for i in s:  


        if (i == word): 


            return True


    return False

def is_samepatterns(colors, patterns):    


    if len(colors) != len(patterns):


        return False    


    sdict = {}


    pset = set()


    sset = set()    


    for i in range(len(patterns)):


        pset.add(patterns[i])


        sset.add(colors[i])


        if patterns[i] not in sdict.keys():


            sdict[patterns[i]] = []





        keys = sdict[patterns[i]]


        keys.append(colors[i])


        sdict[patterns[i]] = keys





    if len(pset) != len(sset):


        return False   





    for values in sdict.values():





        for i in range(len(values) - 1):


            if values[i] != values[i+1]:


                return False





    return True


if __name__ == "__main__":
    pass
