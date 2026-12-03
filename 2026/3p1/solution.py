grid = [[c == "#" for c in r] for r in open(0).read().strip().splitlines()]


def is_square(r1, c1, r2, c2):
    if r2 - r1 == c2 - c1 and grid[r1][c1] == grid[r2][c2] == grid[r1][c2] == grid[r2][c1] == True:
        return True
    return False


count = 0
for r1 in range(len(grid)):
    for c1 in range(len(grid[0])):
        if not grid[r1][c1]:
            continue
        for side in range(1, min(len(grid) - r1, len(grid[0]) - c1)):
            if is_square(r1, c1, r1 + side, c1 + side):
                count += 1

print(count)

