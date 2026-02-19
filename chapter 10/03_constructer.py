class Employee:
    name="Sulav"
    language="Python"
    salary=12000

def __init__(self):#constructor 
    print("This is a constructor")

def getInfo(self):
    print(f"The name is {self.name}, language is {self.language}, and salary is {self.salary}")

sulav=Employee()
print(sulav.name,sulav.language,sulav.salary)
sulav.getInfo()# we must call getInfo but not need to call __init__ because it is a constructor and it will automatically call when we create an object of the class.