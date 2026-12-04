```python
import sys

def main():
    n, m = map(int, sys.stdin.readline().split())
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u, v, w = map(int, sys.stdin.readline().split())
        graph[u - 1].append((v - 1, w))

    distance = [float('inf')] * n
    distance[0] = 0

    for _ in range(n - 1):
        for u in range(n):
            for v, w in graph[u]:
                distance[v] = min(distance[v], distance[u] + w)

    if distance[-1] == float('inf'):
        print(-1)
    else:
        print(distance[-1])

if __name__ == "__main__":
    main()
```