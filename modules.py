#A module is a python file that we can reuse in another python file. 
#It is a way to organize our code and make it more modular. 
#We can import a module in another python file and use the functions and variables defined in that module.

import math as m
print (m.log10(10))
print(m.pow(2, 2))

import random as r
print(r.randint(1, 100))

import datetime as dt
today = dt.datetime.today()
print(today.year)
print(today.month)
print(today.hour)