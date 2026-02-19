# Write a program to search a word in a file and display how many times it occurs.
f=open("practice02.txt")
data=f.read()
if "Python"in data:
    print(f"it is present and it occurs\t{data.count('Python')} times")
else:
    print(f"No any Python present in the file")
f.close()
