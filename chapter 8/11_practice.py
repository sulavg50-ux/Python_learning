def fun1(num):
    for i in range(1, 11):
        mul=num*i
        print(f"{num}*{i}={num*i}")

num=int(input("Enter a number"))
fun1(num)