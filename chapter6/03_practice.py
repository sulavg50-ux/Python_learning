a=int(input("Enter a number 1:"))
a1=int(input("Enter a number 2:"))
a2=int(input("Enter a number 3:"))
a3=int(input("Enter a number 4:"))
if(a>a1 and a>a2 and a>a3):
    print("Greatest is ",a)
elif(a1>a and a>a2 and a>a3):
    print("Greatest is",a1)
elif(a2>a and a2>a1 and a2>a3):
    print("Highest is ",a2)
elif(a3>a and a3>a2 and a3>a1):
    print("Highest is ", a3)