```python
import sys
from collections import defaultdict

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def main():
    n = read_int()
    w = list(read_ints())
    graph = defaultdict(list)
    for _ in range(n):
        u, v = read_ints()
        graph[u-1].append(v-1)
        graph[v-1].append(u-1)

    max_population = 0

    # Try to place a tower in each village
    for i in range(n):
        # Check if it's possible to place a tower in village i
        neighbors = graph[i]
        population = w[i]
        visited = set([i])
        stack = [i]
        while stack:
            node = stack.pop()
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
                    # If a neighbor is not connected to village i, add its population
                    if neighbor not in neighbors:
                        population += w[neighbor]

        max_population = max(max_population, population)

    print(max_population)

if __name__ == "__main__":
    main()
```