marks={
    "Sulav":34,
    "Suman":20,
    "Rohan":90
}

print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"Sulav": 29})
print(marks)
print(marks.get("Sulav"))
marks.pop("Sulav")
print(marks)