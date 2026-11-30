import ast

x = [[ast.literal_eval(l.splitlines()[0]), ast.literal_eval(l.splitlines()[1])] for l in open(0).read().strip().split("\n\n")]

def compare(a, b):
    if isinstance(a, int) and isinstance(b, int):
        if a < b:
            return True
        if a > b:
            return False
        return None  # Equal: inconclusive

    if isinstance(a, list) and isinstance(b, list):
        for left, right in zip(a, b):
            res = compare(left, right)
            if res is not None:  # Only stop if a decision was actually made
                return res
        # If all overlapping elements were equal, decide by length:
        if len(a) < len(b):
            return True
        if len(a) > len(b):
            return False
        return None  # Same length and all elements equal: inconclusive

    if isinstance(a, list) and isinstance(b, int):
        return compare(a, [b])
    if isinstance(a, int) and isinstance(b, list):
        return compare([a], b)

t = 0
for i, p in enumerate(x):
    if compare(p[0], p[1]):
        t += (i + 1)

print(t)