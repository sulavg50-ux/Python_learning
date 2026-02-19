f=open("file.txt")
lines=f.readlines()#return a list of lines
print(lines)
f.close()

f=open("file.txt")
line1=f.readline()
print(line1)
f.close()