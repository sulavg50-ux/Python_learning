with open("data.txt", "r") as f:
    for line in f:
        line = line.strip()   # remove extra spaces/newline
        if line and line[0].lower() in "aeiou":
            print(line)
