x = [[[int(c[2:]) for c in b.split(", ")] for b in a.strip().removeprefix("Sensor at ").split(": closest beacon is at ")] for a in open(0).readlines()]

dist = lambda x1, y1, x2, y2: abs(x2 - x1) + abs(y2 - y1)

ranges = [(p[0][0], p[0][1], dist(p[0][0], p[0][1], p[1][0], p[1][1])) for p in x]

taken = [(a[0][0], a[0][1]) for a in x]
taken.extend([(a[1][0], a[1][1]) for a in x])
taken = set(taken)

if len(x) == 14:
    # aot
    y = 10
else:
    # aos
    y = 2000000

left = min([a[0] - a[2] for a in ranges])
right = max([a[0] + a[2] for a in ranges])

t = 0
for x in range(left, right):
    if (x, y) in taken:
        continue
    f = False
    for r in ranges:
        if dist(x, y, r[0], r[1]) <= r[2]:
            f = True
            break
    if f:
        t += 1

    # if x % 100000 == 0:
    #     print(left, right, x)

print(t)