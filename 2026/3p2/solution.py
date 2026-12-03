grid = [[c == "#" for c in r] for r in open(0).read().strip().splitlines()]

points = [(r, c) for r, row in enumerate(grid) for c, filled in enumerate(row) if filled]
point_set = set(points)
squares = set()

for i, (r1, c1) in enumerate(points):
    for j in range(i + 1, len(points)):
        r2, c2 = points[j]
        dr, dc = r2 - r1, c2 - c1
        for direction in (-1, 1):
            offset_r, offset_c = direction * dc, direction * -dr
            corner1 = r1 + offset_r, c1 + offset_c
            corner2 = r2 + offset_r, c2 + offset_c
            if corner1 in point_set and corner2 in point_set:
                squares.add(frozenset(((r1, c1), (r2, c2), corner1, corner2)))

print(len(squares))

