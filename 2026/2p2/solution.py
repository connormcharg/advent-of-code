x = open(0).read().strip()
m = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

x = [m[a] for a in x]

def distance(a, b):
    if a == b:
        return 6
    elif a < b:
        return b - a
    else: # a > b
        c = b + 6
        return c - a

def sort_program(p):
    r = []
    c = 0

    while p != []:
        d = [distance(c, n) for n in p]
        bi = d.index(max(d))
        b = p[bi]
        r.append(b)
        p.remove(b)
        c += d[bi]
        if c > 5:
            c -= 6

    return r

p = sort_program(x)

pos = 0
d = 0

for w in p:
    while True:
        pos += 1
        d += 1
        if pos > 5:
            pos %= 6
        if pos == w:
            break

print(d)