To solve the problem of finding the minimum travel time from city 1 to city n in a directed graph with potentially negative weights, we can use the Bellman-Ford algorithm. This algorithm is particularly suitable for graphs with negative weights and can also detect negative cycles, although in this problem, we are guaranteed that there are no negative cycles.

Here's a complete Python program that implements the Bellman-Ford algorithm to solve the problem:

```python
import sys

def bellman_ford(n, edges, start):
    # Initialize distances from start to all other vertices as infinite
    distances = [float('inf')] * (n + 1)
    distances[start] = 0  # Distance to the start vertex is 0

    # Relax edges up to n-1 times
    for _ in range(n - 1):
        for u, v, w in edges:
            if distances[u] != float('inf') and distances[u] + w < distances[v]:
                distances[v] = distances[u] + w

    return distances

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read number of cities (n) and roads (m)
    n, m = map(int, data[0].split())
    
    edges = []
    
    # Read each road information
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        edges.append((u, v, w))
    
    # Get the minimum distances from city 1
    distances = bellman_ford(n, edges, 1)
    
    # The answer is the distance to city n
    result = distances[n]
    
    # If the distance is still infinity, city n is not reachable
    if result == float('inf'):
        print(-1)
    else:
        print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of cities `n` and the number of roads `m`. The subsequent lines contain the road information.

2. **Edge List**: We create a list of edges where each edge is represented as a tuple `(u, v, w)` indicating a road from city `u` to city `v` with a travel time of `w`.

3. **Bellman-Ford Algorithm**:
   - We initialize a distance list where the distance to the starting city (city 1) is set to 0 and all other distances are set to infinity.
   - We perform `n-1` iterations over all edges to relax them. If we find a shorter path to a city through another city, we update the distance.

4. **Output**: After running the Bellman-Ford algorithm, we check the distance to city `n`. If it remains infinity, it means city `n` is not reachable from city `1`, and we print `-1`. Otherwise, we print the minimum travel time.

### Complexity:
- The time complexity of the Bellman-Ford algorithm is O(n * m), which is efficient enough given the constraints (n ≤ 2000, m ≤ 5000).