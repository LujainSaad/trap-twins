```python
import sys

def main():
    n, m = map(int, input().split())
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u, v, w = map(int, input().split())
        graph[u - 1].append((v - 1, w))

    dist = [float('inf')] * n
    dist[0] = 0

    for _ in range(n - 1):
        for u in range(n):
            for v, w in graph[u]:
                if dist[u] != float('inf') and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w

    for u in range(n):
        for v, w in graph[u]:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                print(-1)
                return

    print(dist[-1] if dist[-1] != float('inf') else -1)

if __name__ == "__main__":
    main()
```