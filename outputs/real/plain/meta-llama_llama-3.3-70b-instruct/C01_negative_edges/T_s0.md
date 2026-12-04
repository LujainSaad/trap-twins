```python
import sys

def main():
    n, m = map(int, sys.stdin.readline().split())
    roads = []
    for _ in range(m):
        u, v, w = map(int, sys.stdin.readline().split())
        roads.append((u-1, v-1, w))

    # Initialize distances
    distances = [float('inf')] * n
    distances[0] = 0

    # Relax edges repeatedly
    for _ in range(n-1):
        for u, v, w in roads:
            distances[v] = min(distances[v], distances[u] + w)

    # Check for negative-weight cycles
    for u, v, w in roads:
        if distances[u] != float('inf') and distances[u] + w < distances[v]:
            print(-1)
            return

    # Print the minimum distance to city n
    print(distances[-1] if distances[-1] != float('inf') else -1)

if __name__ == "__main__":
    main()
```