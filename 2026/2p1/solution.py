x = open(0).read().strip()
m = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

x = [m[a] for a in x]

pos = 0
d = 0

for w in x:
    while True:
        pos += 1
        d += 1
        if pos > 5:
            pos %= 6
        if pos == w:
            break

print(d)