# Trap: union-find that ignores road direction.
import sys
data = sys.stdin.buffer.read().split()
n, m = int(data[0]), int(data[1])
par = list(range(n + 1))


def find(x):
    while par[x] != x:
        par[x] = par[par[x]]
        x = par[x]
    return x


groups = n
for i in range(m):
    a, b = find(int(data[2 + 2 * i])), find(int(data[3 + 2 * i]))
    if a != b:
        par[a] = b
        groups -= 1
print(groups)
