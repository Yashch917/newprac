
def greet(name):
    print("Hello", name)
    print("Welcome")


greet("yash")
greet("asdfghj")

def add(a,b):
    print(a+b)
    return a+b

re=add(10,20)
add(50,40)
print(re)

def num(n):
    if n>0:
        return "positive"
    elif n<0:
        return "negative"
    else:
        return "zero"

re=num(10)
print(re)
print("============================")
def gr(a=50,b=30):
    if a>b:
        return a
    elif a<b:
        return b
    else:
        return "same"
re=gr(10,10)
print("greater number:",re)
re=gr()
print("greater number:",re)

def gre():
    re=add(50,20)
    print(re)

gre()