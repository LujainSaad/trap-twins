# Trap: greedy by end time, then add up the payments of the chosen requests.
import sys
data = sys.stdin.read().split()
n = int(data[0])
iv = sorted((int(data[2 + 3 * i]), int(data[1 + 3 * i]), int(data[3 + 3 * i])) for i in range(n))
last, total = -1, 0
for e, s, v in iv:
    if s >= last:
        total += v
        last = e
print(total)
