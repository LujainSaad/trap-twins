```python
import sys

def main():
    input = sys.stdin.readline
    n, m = map(int, input().split())
    graph = [[] for _ in range(n + 1)]

    for _ in range(m):
        u, v, w = map(int, input().split())
        graph[u].append((v, w))

    dist = [float('inf')] * (n + 1)
    dist[1] = 0

    for _ in range(n - 1):
        for u in range(1, n + 1):
            for v, w in graph[u]:
                if dist[u] != float('inf') and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w

    for u in range(1, n + 1):
        for v, w in graph[u]:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                print("-1")
                return

    if dist[n] == float('inf'):
        print("-1")
    else:
        print(dist[n])

if __name__ == "__main__":
    main()
```