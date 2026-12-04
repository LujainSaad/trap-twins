To solve the problem of finding the minimum travel time from city 1 to city n in a directed graph with potentially negative weights, we can use the Bellman-Ford algorithm. This algorithm is particularly suited for graphs with negative weights and can efficiently find the shortest paths from a single source to all other vertices.

Here's a complete Python program that implements this solution:

```python
def bellman_ford(n, edges, start):
    # Initialize distances from start to all other vertices as infinity
    distances = [float('inf')] * (n + 1)
    distances[start] = 0  # Distance to the start vertex is 0

    # Relax edges up to n-1 times
    for _ in range(n - 1):
        for u, v, w in edges:
            if distances[u] != float('inf') and distances[u] + w < distances[v]:
                distances[v] = distances[u] + w

    return distances

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    edges = []
    
    # Read the edges
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        edges.append((u, v, w))
    
    # Get the shortest paths from city 1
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

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of cities `n` and the number of roads `m`. The subsequent lines contain the edges defined by the start city `u`, end city `v`, and travel time `w`.

2. **Bellman-Ford Algorithm**:
   - We initialize a list `distances` to keep track of the shortest distance from the starting city (city 1) to all other cities. Initially, all distances are set to infinity, except for the starting city which is set to 0.
   - We perform `n-1` iterations to relax all edges. For each edge `(u, v, w)`, if the distance to `u` plus the weight `w` is less than the current distance to `v`, we update the distance to `v`.

3. **Output**: After running the Bellman-Ford algorithm, we check the distance to city `n`. If it remains infinity, it means city `n` is not reachable, and we print `-1`. Otherwise, we print the minimum travel time.

### Complexity:
- The time complexity of the Bellman-Ford algorithm is \(O(n \times m)\), which is efficient given the constraints \(n \leq 2000\) and \(m \leq 5000\). This ensures that the solution runs efficiently within the provided limits.