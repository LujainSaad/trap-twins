```python
import sys

def main():
    n, m = map(int, sys.stdin.readline().split())
    roads = []
    for _ in range(m):
        ui, vi, wi = map(int, sys.stdin.readline().split())
        roads.append((ui, vi, wi))

    # Initialize distances
    distances = [float('inf')] * (n + 1)
    distances[1] = 0

    # Relax edges repeatedly
    for _ in range(n - 1):
        for ui, vi, wi in roads:
            if distances[ui] != float('inf') and distances[ui] + wi < distances[vi]:
                distances[vi] = distances[ui] + wi

    # Check for negative-weight cycles
    for ui, vi, wi in roads:
        if distances[ui] != float('inf') and distances[ui] + wi < distances[vi]:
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