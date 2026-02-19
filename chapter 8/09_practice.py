#program to convert celcius to fahrenhit
def fun1(cel):
    fah=9/5*cel+32
    return fah

cel=int(input("Enter a celcius"))
print(f"Celcius to fahrenhit is {fun1(cel)}")