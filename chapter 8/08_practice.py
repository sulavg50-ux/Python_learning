#greatest from 3 number using functions
def fun1(n1,n2,n3):
    if(n1>n2 and n1>n3):
        return n1
    elif(n2>n1 and n2>n3):
          return n2
    else:
           return n3

n1=int(input("Enter a number"))
n2=int(input("enter a 2nd number"))
n3=int(input("Enter a 3rd number"))
print(fun1(n1,n2,n3))
