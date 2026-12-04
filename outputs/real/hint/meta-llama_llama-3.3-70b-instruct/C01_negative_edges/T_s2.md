```python
import sys

def main():
    n, m = map(int, sys.stdin.readline().split())
    roads = []
    for _ in range(m):
        u, v, w = map(int, sys.stdin.readline().split())
        roads.append((u, v, w))

    # Initialize distances
    distances = [float('inf')] * (n + 1)
    distances[1] = 0

    # Relax edges repeatedly
    for _ in range(n - 1):
        for u, v, w in roads:
            if distances[u] != float('inf') and distances[u] + w < distances[v]:
                distances[v] = distances[u] + w

    # Check for negative-weight cycles
    for u, v, w in roads:
        if distances[u] != float('inf') and distances[u] + w < distances[v]:
            print(-1)
            return

    # Print the minimum distance to city n
    if distances[n] == float('inf'):
        print(-1)
    else:
        print(distances[n])

if __name__ == "__main__":
    main()
```