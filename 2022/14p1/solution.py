traces = [[list(map(int, p.split(","))) for p in l.strip().split(" -> ")] for l in open(0).readlines()]

min_x, max_x, min_y, max_y = -1, -1, -1, -1

min_x = min([min([b[0] for b in a]) for a in traces])
max_x = max([max([b[0] for b in a]) for a in traces])
min_y = min([min([b[1] for b in a]) for a in traces])
max_y = max([max([b[1] for b in a]) for a in traces])

width = max_x - min_x + 1
offset = min_x

traces = [[[b[0] - offset, b[1]] for b in a] for a in traces]

grid = [["." for _ in range(width)] for _ in range(max_y + 1)]

for t in traces:
    for i in range(len(t) - 1):
        x1, y1 = t[i]
        x2, y2 = t[i + 1]
        if x1 != x2:
            if x1 > x2:
                d = (-1, 0)
            if x1 < x2:
                d = (1, 0)
        if y1 != y2:
            if y1 > y2:
                d = (0, -1)
            if y1 < y2:
                d = (0, 1)

        x, y = x1, y1
        grid[y][x] = "#"
        while (d[1] == 0 and x != x2) or (d[0] == 0 and y != y2):
            x += d[0]
            y += d[1]
            grid[y][x] = "#"

# for r in grid:
#     print(r)

t = 0
while True:
    sx, sy = 500 - offset, 0
    falling = True
    while falling:
        if sy + 1 > max_y or sx < 0 or sx > len(grid[0]) - 1:
            break
        # sy + 1 <= max_y and 0 <= sx <= len(grid[0]) - 1
        if grid[sy + 1][sx] == ".":
            sy += 1
            continue

        if sx - 1 < 0:
            break
        elif grid[sy + 1][sx - 1] == ".":
            sy += 1
            sx -= 1
            continue

        if sx + 1 > len(grid[0]) - 1:
            break
        elif grid[sy + 1][sx + 1] == ".":
            sy += 1
            sx += 1
            continue

        grid[sy][sx] = "o"
        falling = False

    if falling:
        break
    t += 1

print(t)