# copy the content of one file to another
f=open("practice.poem.txt")
data=f.read()
f.close()
f=open("copy.txt","w")
f.write(data)
f.close()
