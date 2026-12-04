To solve the problem of finding the minimum travel time from city 1 to city n in a directed graph with potentially negative weights, we can use the Bellman-Ford algorithm. This algorithm is well-suited for graphs with negative weights and can handle the constraints given in the problem.

Here's a breakdown of the approach:

1. **Input Reading**: We will read the number of cities (n) and roads (m), followed by the details of each road which includes the start city, end city, and the travel time.

2. **Graph Representation**: We'll represent the graph using an edge list since we need to iterate over all edges multiple times.

3. **Bellman-Ford Algorithm**:
   - Initialize a distance array where the distance to the starting city (city 1) is 0 and all other cities are set to infinity.
   - Relax all edges up to n-1 times. For each edge, if the distance to the start city plus the edge weight is less than the distance to the end city, update the distance to the end city.
   - After n-1 iterations, the distances will reflect the shortest paths from city 1 to all other cities.

4. **Output**: Finally, we check the distance to city n. If it remains infinity, it means city n is unreachable from city 1, and we should output -1. Otherwise, we output the distance.

Here is the complete Python program implementing the above logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Initialize edges list
    edges = []
    
    # Read edges
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        edges.append((u, v, w))
    
    # Initialize distances
    inf = float('inf')
    distance = [inf] * (n + 1)
    distance[1] = 0  # Starting point
    
    # Bellman-Ford algorithm
    for _ in range(n - 1):
        for u, v, w in edges:
            if distance[u] != inf and distance[u] + w < distance[v]:
                distance[v] = distance[u] + w
    
    # Result
    result = distance[n]
    print(result if result != inf else -1)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially since the number of roads can be large.
- We store the edges in a list for easy access during the relaxation step of the Bellman-Ford algorithm.
- The distance array is initialized to infinity, except for the starting city (city 1), which is set to 0.
- We perform the relaxation step for `n-1` iterations, which is sufficient to find the shortest paths in a graph without negative cycles.
- Finally, we check the distance to city n and print the result accordingly.

This implementation efficiently handles the constraints provided and correctly computes the minimum travel time or indicates if city n is unreachable.