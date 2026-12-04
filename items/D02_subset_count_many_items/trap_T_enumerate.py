# Trap: enumerate all 2^n subset sums, as in the original problem.
import sys
data = sys.stdin.read().split()
n, S = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
sums = [0]
for x in a:
    sums += [s + x for s in sums]
print(sums.count(S) % (10**9 + 7))
