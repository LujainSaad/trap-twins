# Both are permutations: map a to positions in b, then take the longest increasing subsequence.
import sys
from bisect import bisect_left
data = sys.stdin.read().split()
n, m = int(data[0]), int(data[1])
a = data[2:2 + n]
b = data[2 + n:2 + n + m]
pos = {v: i for i, v in enumerate(b)}
tails = []
for v in a:
    p = pos[v]
    i = bisect_left(tails, p)
    if i == len(tails):
        tails.append(p)
    else:
        tails[i] = p
print(len(tails))
