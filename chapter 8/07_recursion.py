#print from n to 1
def print_numbers(n):
    if(n==0 and n==1):
        return 1
    else:
        print_numbers(n-1)

n=int(input("Enter a number"))
print(f"The number from{print_numbers(n)}")