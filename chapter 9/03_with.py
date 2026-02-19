f= open("file.txt")
data = f.read()
f.close()


#same method is done using with statement
with open("file.txt")as f:
    print(f.read())

# now we dont need to close file

# for write to file using with
with open("file.txt","w")as f:
    f.write("This is an amazing")
    