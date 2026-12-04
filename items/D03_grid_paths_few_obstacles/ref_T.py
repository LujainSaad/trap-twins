# Combinatorics over the sorted blocked cells, O(h + w + k^2).
import sys
data = sys.stdin.read().split()
h, w, k = int(data[0]), int(data[1]), int(data[2])
M = 10**9 + 7
pts = sorted((int(data[3 + 2 * i]), int(data[4 + 2 * i])) for i in range(k))
pts.append((h, w))
N = h + w
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % M
inv = [1] * (N + 1)
inv[N] = pow(fact[N], M - 2, M)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % M


def paths(dr, dc):
    return fact[dr + dc] * inv[dr] % M * inv[dc] % M


f = []
for i, (r, c) in enumerate(pts):
    val = paths(r - 1, c - 1)
    for j in range(i):
        rj, cj = pts[j]
        if rj <= r and cj <= c:
            val -= f[j] * paths(r - rj, c - cj)
    f.append(val % M)
print(f[-1])
