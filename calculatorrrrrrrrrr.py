print("Welcome to the calculator")
def add(a,b):
    return(a+b)
def sub(a,b):
    return(a-b)
def div(a,b):
    return(a/b)
def mul(a,b):
    return(a*b)
try:
    choice=int(input("choose 1-addtiton,2-subtraction,3-division,4-multiplication"))
    if choice==1:
        a=float(input("Enter a no"))
        b=float(input("Enter a no"))
        result = add(a,b)
        print(result)
    if choice==2:
        a=float(input("Enter a no"))
        b=float(input("Enter a no"))
        result = sub(a,b)
        print(result)
    if choice==3:
        a=float(input("Enter a no"))
        b=float(input("Enter a no"))
        result = div(a,b)
        print(result)
    if choice==4:
        a=float(input("Enter a no"))
        b=float(input("Enter a no"))
        result = mul(a,b)
        print(result)
except ValueError:
    print("Type a no.")
except ZeroDivisionError:
    print("do not divide by 0!!")
finally:
    print('done using calculator')