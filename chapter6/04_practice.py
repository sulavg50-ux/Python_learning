marks1=int(input("Enter a number"))
marks2=int(input("Enter a number"))
marks3=int(input("Enter a number"))

total_percentage= (marks1 + marks2 + marks3)/300*100
print(total_percentage)
if(total_percentage>=40 and marks1>33 and marks2>33 and marks3>33):
    print("You are pass")
else:
    print("You are failed sorry")