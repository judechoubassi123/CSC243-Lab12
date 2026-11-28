scores = []

try:
    with open("scores.txt", "r") as file:
        for line in file:
            parts = line.strip().split(",")
            try:
                scores.append([parts[0], int(parts[1])])
            except ValueError:
                continue

except FileNotFoundError:
    print("File not found.")

for contestant in scores:
    if contestant[0] == "Karim":
        print(contestant[1])

print(len(scores))

for contestant in scores:
    if contestant[0] == "Maya":
        contestant[1] = 88

scores = [c for c in scores if c[0] != "Nour"]

with open("scores.txt", "w") as file:
    for c in scores:
        file.write(c[0] + "," + str(c[1]) + "\n")

with open("pass.txt", "w") as file:
    for c in scores:
        if c[1] >= 60:
            file.write(c[0] + "\n")