# Reference solution for T: Bellman-Ford (no negative cycles guaranteed).
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    edges = []
    idx = 2
    for _ in range(m):
        u, v, w = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        edges.append((u, v, w))
    INF = float("inf")
    d = [INF] * (n + 1)
    d[1] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if d[u] != INF and d[u] + w < d[v]:
                d[v] = d[u] + w
                changed = True
        if not changed:
            break
    print(d[n] if d[n] != INF else -1)

main()
