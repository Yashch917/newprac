loc="global"
def local():
    loc="local"
    print(loc)
local()
print(loc)
print("===================")
loc="global"
def local():
    global loc
    loc="local"
    print(loc)
local()
print(loc)

print("=========Modules=========")
import calc
result=calc.add(10,20)
print(result)

from calc import sub
result=sub(20,10)
print(result)

print("=========Built in Modules=========")
print("=========math=========")
import math
print(f"Square root {math.sqrt(25)}")
print(f"Power {math.pow(2,3)}")
print(f"Ceiling {math.ceil(4.2)}")
print(f"Floor {math.floor(4.8)}")
print(f"Factorial {math.factorial(5)}")

print("=========random=========")
import random
print(random.randint(1,10))
l=["a","b","c","d"]
print(random.choice(l))

print("=========datetime=========")
import datetime
print(datetime.date.today())
print(datetime.datetime.now())