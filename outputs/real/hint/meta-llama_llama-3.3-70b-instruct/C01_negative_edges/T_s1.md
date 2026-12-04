```python
import sys

def main():
    input = sys.stdin.readline

    n, m = map(int, input().split())
    roads = [[] for _ in range(n + 1)]

    for _ in range(m):
        u, v, w = map(int, input().split())
        roads[u].append((v, w))

    dist = [float('inf')] * (n + 1)
    dist[1] = 0

    for _ in range(n - 1):
        for i in range(1, n + 1):
            for v, w in roads[i]:
                if dist[i] != float('inf') and dist[i] + w < dist[v]:
                    dist[v] = dist[i] + w

    for i in range(1, n + 1):
        for v, w in roads[i]:
            if dist[i] != float('inf') and dist[i] + w < dist[v]:
                dist[v] = dist[i] + w

    if dist[n] == float('inf'):
        print(-1)
    else:
        print(dist[n])

if __name__ == "__main__":
    main()
```