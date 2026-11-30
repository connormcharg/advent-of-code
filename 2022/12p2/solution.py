from math import inf
from string import ascii_lowercase

x = [list(l.strip()) for l in open(0).readlines()]

# (r1, c1, n) where r1, c1 is the current square and n is the number of steps taken to reach the current square


dirs = ((-1, 0), (0, -1), (0, 1), (1, 0))
end = None
letter_vals = {l: v for v, l in enumerate(list(ascii_lowercase))}
max_r = len(x) - 1
max_c = len(x[0]) - 1

for r in range(len(x)):
    for c in range(len(x[r])):
        if x[r][c] == "S":
            x[r][c] = "a"
        if x[r][c] == "E":
            end = (r, c)
            x[r][c] = "z"

start_points = []

grid = [[] for _ in range(len(x))]
for r in range(len(x)):
    for c in range(len(x[r])):
        grid[r].append(letter_vals[x[r][c]])

for r in range(len(grid)):
    for c in range(len(grid[r])):
        if grid[r][c] == 0:
            start_points.append((r, c))

def solve(r, c):
    squares = []
    visited = set()
    squares.append((r, c, 0))

    while squares != []:
        new_squares = []

        for r, c, n in squares:
            if (r, c) in visited:
                continue
            visited.add((r, c))

            if (r, c) == end:
                return n

            for dr, dc in dirs:
                r2, c2 = r + dr, c + dc

                if 0 <= r2 <= max_r and 0 <= c2 <= max_c:
                    if grid[r2][c2] <= grid[r][c] + 1:
                        new_squares.append((r2, c2, n + 1))

        squares = new_squares

least = inf
for r, c in start_points:
    x = solve(r, c)
    if x:
        least = min(least, x)

print(least)