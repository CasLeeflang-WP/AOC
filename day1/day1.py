from collections import Counter

with open('input.txt') as file:
    inputs = [line.rstrip() for line in file]
counts = Counter(inputs).most_common()[:-4:-1]

total = 1 
for x,y in counts:
    total = total * int(x)
print (total)
