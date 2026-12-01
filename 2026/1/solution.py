ids = [int(i) for i in open(0).read().strip().splitlines()]

freq = {}

for id in ids:
    if id in freq:
        freq[id] += 1
    else:
        freq[id] = 1

freq = [(v, k) for k, v in freq.items()]

# freq.sort(reverse=True) # p1
freq.sort() # p2

print(freq[0][1]*freq[1][1]*freq[2][1])