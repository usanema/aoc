counter = {}

with open("input.txt", "r") as file:
    for line in file:
        counter[line.strip()] = counter.get(line.strip(), 0) + 1

posortowany = dict(sorted(counter.items(), key=lambda x: x[1], reverse=False))

mul=int(1)
for key,val in list(posortowany.items())[:3]:
    print(f"{key} : {val}")
    mul=mul*int(key)
print(mul)
