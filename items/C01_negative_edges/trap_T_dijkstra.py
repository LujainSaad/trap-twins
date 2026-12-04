# Trap solution: textbook Dijkstra with a visited set (wrong with negative weights).
import sys, heapq

def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    g = [[] for _ in range(n + 1)]
    idx = 2
    for _ in range(m):
        u, v, w = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        g[u].append((v, w))
    INF = float("inf")
    d = [INF] * (n + 1)
    d[1] = 0
    done = [False] * (n + 1)
    pq = [(0, 1)]
    while pq:
        du, u = heapq.heappop(pq)
        if done[u]:
            continue
        done[u] = True
        for v, w in g[u]:
            if not done[v] and du + w < d[v]:
                d[v] = du + w
                heapq.heappush(pq, (d[v], v))
    print(d[n] if d[n] != INF else -1)

main()
