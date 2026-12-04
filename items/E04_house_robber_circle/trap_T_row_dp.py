# Trap: the DP for houses in a row.
import sys
data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
take, skip = 0, 0
for x in a:
    take, skip = skip + x, max(take, skip)
print(max(take, skip))
