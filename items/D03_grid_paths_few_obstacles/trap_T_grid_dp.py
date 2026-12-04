# Trap: DP over every cell, as in the original problem.
import sys
data = sys.stdin.read().split()
h, w, k = int(data[0]), int(data[1]), int(data[2])
M = 10**9 + 7
blocked = set()
for i in range(k):
    blocked.add((int(data[3 + 2 * i]), int(data[4 + 2 * i])))
row = [0] * (w + 1)
row[1] = 1
for r in range(1, h + 1):
    for c in range(1, w + 1):
        if (r, c) in blocked:
            row[c] = 0
        elif r > 1 or c > 1:
            row[c] = (row[c] + row[c - 1]) % M
print(row[w])
