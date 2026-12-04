To solve this problem, we need to determine the number of friend circles in a school where each friend circle is defined as the largest set of students where any two students are connected through a chain of friendships. The solution involves modeling the students and their friendships as a graph and then finding the connected components in this graph. Each connected component represents a friend circle.

### Approach
1. **Problem Analysis**: The problem can be reduced to finding the number of connected components in an undirected graph. Each student is a node, and each friendship is an edge connecting two nodes. The friend circles correspond to the connected components of this graph.
2. **Algorithm Selection**: We use the **Union-Find (Disjoint Set Union, DSU)** data structure to efficiently manage and merge the sets of connected students. This structure supports two primary operations:
   - **Find**: Determines which set a particular element belongs to. It also applies path compression to optimize future queries.
   - **Union**: Merges two sets into one. It uses union by rank to keep the tree flat, ensuring efficient operations.
3. **Complexity Analysis**: 
   - **Time Complexity**: The time complexity for each Union or Find operation is nearly constant, O(α(n)), where α is the inverse Ackermann function. For all m edges and n nodes, the total time complexity is O(m α(n)), which is efficient for the given constraints (n and m up to 2·10^5).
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
    parent = [i for i in range(n+1)]
    rank = [0] * (n+1)
    count = n
    
    def find(x):
        root = x
        while root != parent[root]:
            root = parent[root]
        current = x
        while current != root:
            next_node = parent[current]
            parent[current] = root
            current = next_node
        return root

    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        ru = find(u)
        rv = find(v)
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            parent[ru] = rv
        elif rank[ru] > rank[rv]:
            parent[rv] = ru
        else:
            parent[rv] = ru
            rank[ru] += 1
        count -= 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `parent` array initializes each student as their own parent (each student starts in their own set). The `rank` array helps in keeping the union operations efficient.
2. **Find Function**: The `find` function locates the root of a node while applying path compression. This optimization flattens the structure of the tree, making future queries faster.
3. **Processing Friendships**: For each friendship (edge) between students `u` and `v`, the algorithm checks if they belong to the same set using `find`. If not, it merges their sets using `union`, which adjusts the parent pointers and ranks. Each merge reduces the count of friend circles by one.
4. **Output**: After processing all friendships, the remaining count represents the number of distinct friend circles (connected components).

This approach efficiently handles the problem by leveraging the Union-Find data structure with path compression and union by rank, ensuring optimal performance for large inputs.