# DP over total value: least weight for each value, O(n * sum of values).
import sys
data = sys.stdin.read().split()
n, W = int(data[0]), int(data[1])
items = [(int(data[2 + 2 * i]), int(data[3 + 2 * i])) for i in range(n)]
V = sum(v for w, v in items)
INF = float("inf")
best = [0] + [INF] * V
for w, v in items:
    for s in range(V, v - 1, -1):
        t = best[s - v] + w
        if t < best[s]:
            best[s] = t
print(max(s for s in range(V + 1) if best[s] <= W))
