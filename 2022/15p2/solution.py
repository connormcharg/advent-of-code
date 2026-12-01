x = [[[int(c[2:]) for c in b.split(", ")] for b in a.strip().removeprefix("Sensor at ").split(": closest beacon is at ")] for a in open(0).readlines()]

dist = lambda x1, y1, x2, y2: abs(x2 - x1) + abs(y2 - y1)

ranges = [(p[0][0], p[0][1], dist(p[0][0], p[0][1], p[1][0], p[1][1])) for p in x]

taken = [(a[0][0], a[0][1]) for a in x]
taken.extend([(a[1][0], a[1][1]) for a in x])
taken = set(taken)

print(ranges)

# walk outside each diamond to find the first empty one