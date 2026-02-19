f=open("practice.poem.txt")
data=f.read()
if("Twinkle"in data):
    print("Yes it is present")
else:
    print("No present")
f.close()