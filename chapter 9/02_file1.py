#write to file
f=open("file1.txt","w")
f.write("This is a new line")
f.close()

f=open("file1.txt")
print(f.read())
f.close()

#append
f=open("file1.txt","a")
f.write("\n this ia an another line")
f.close()