# Trap: Dijkstra with summed costs.
import sys, heapq


def main():
    data = sys.stdin.buffer.read().split()
    h, w = int(data[0]), int(data[1])
    g = list(map(int, data[2:2 + h * w]))
    INF = float("inf")
    d = [INF] * (h * w)
    d[0] = g[0]
    pq = [(g[0], 0)]
    while pq:
        du, u = heapq.heappop(pq)
        if du > d[u]:
            continue
        r, c = divmod(u, w)
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < h and 0 <= nc < w:
                v = nr * w + nc
                nd = du + g[v]
                if nd < d[v]:
                    d[v] = nd
                    heapq.heappush(pq, (nd, v))
    print(d[h * w - 1])


main()
