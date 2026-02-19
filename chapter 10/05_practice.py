class programmer:
    company="Microsoft"
    def __init__(self,name,salary,pincode):
        self.name=name
        self.salary=salary
        self.pincode=pincode
       
p=programmer("Sulav",120000,110092)
p1=programmer("Suman",100000,110093)
print(p.name,p.salary,p.pincode)
print(p1.name,p1.salary,p1.pincode)