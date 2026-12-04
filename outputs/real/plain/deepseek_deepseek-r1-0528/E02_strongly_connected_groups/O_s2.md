To solve this problem, we need to determine the number of connected components in an undirected graph. The graph is represented by `n` cities (nodes) and `m` roads (edges) connecting these cities. Two cities belong to the same group if there is a path between them. The solution involves counting these distinct groups.

### Approach
1. **Problem Analysis**: The problem is essentially about finding the number of connected components in an undirected graph. Each connected component represents a group of cities where any two cities are reachable from each other via the roads.
2. **Intuition**: The solution leverages the Union-Find (Disjoint Set Union, DSU) data structure to efficiently manage and merge sets of connected cities. The DSU structure helps in dynamically tracking the connected components as we process each road.
3. **Algorithm Selection**: 
   - **Union-Find with Path Compression and Union by Rank**: This ensures near-constant time complexity for each union and find operation, making the solution efficient even for large inputs (up to 200,000 nodes and edges).
   - **Initialization**: Each city starts as its own parent (root) and rank 0.
   - **Processing Roads**: For each road connecting two cities, we find their roots. If the roots are different, we merge the sets (union operation) and decrement the group count.
4. **Complexity Analysis**: 
   - **Time Complexity**: O(m α(n)), where α(n) is the inverse Ackermann function (effectively constant for practical purposes).
   - **Space Complexity**: O(n) for storing parent and rank arrays.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
        
    n = int(data[0])
    m = int(data[1])
    parent = list(range(n+1))
    rank = [0] * (n+1)
    groups = n
    
    def find(x):
        root = x
        while root != parent[root]:
            root = parent[root]
        temp = x
        while temp != root:
            nxt = parent[temp]
            parent[temp] = root
            temp = nxt
        return root

    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        ru = find(u)
        rv = find(v)
        if ru != rv:
            if rank[ru] < rank[rv]:
                parent[ru] = rv
            elif rank[ru] > rank[rv]:
                parent[rv] = ru
            else:
                parent[rv] = ru
                rank[ru] += 1
            groups -= 1
            
    print(groups)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints. The first two values are `n` (number of cities) and `m` (number of roads).
2. **Initialization**: The `parent` array initializes each city as its own parent, and the `rank` array starts with zeros. The initial group count is `n` (each city is its own group).
3. **Find Function**: This function uses path compression to flatten the structure of the tree, ensuring future queries are faster. It returns the root of the city `x`.
4. **Processing Roads**: For each road, the roots of the connected cities are found. If they differ, the sets are merged (union operation) using union by rank to keep the tree flat, and the group count is decremented.
5. **Output**: The final group count is printed after processing all roads, representing the number of connected components in the graph.

This approach efficiently handles the problem by leveraging Union-Find with optimizations, ensuring optimal performance for large inputs.