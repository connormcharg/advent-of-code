import ast
from functools import cmp_to_key

x = [ast.literal_eval(l.strip()) for l in open(0).read().strip().splitlines() if l.strip() != ""]
x.append([[2]])
x.append([[6]])

def compare(a, b):
    if isinstance(a, int) and isinstance(b, int):
        if a < b:
            return -1
        if a > b:
            return 1
        return 0  # Equal: inconclusive

    if isinstance(a, list) and isinstance(b, list):
        for left, right in zip(a, b):
            res = compare(left, right)
            if res != 0:  # Only stop if a decision was actually made
                return res
        # If all overlapping elements were equal, decide by length:
        if len(a) < len(b):
            return -1
        if len(a) > len(b):
            return 1
        return 0  # Same length and all elements equal: inconclusive

    if isinstance(a, list) and isinstance(b, int):
        return compare(a, [b])
    if isinstance(a, int) and isinstance(b, list):
        return compare([a], b)

x.sort(key=cmp_to_key(compare))
a = x.index([[2]]) + 1
b = x.index([[6]]) + 1

print(x)

print(a * b)