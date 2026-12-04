
To solve this problem, we need to determine the number of friend circles in a school where each friend circle is defined as the largest set of students where any two students are connected through a chain of friendships. The solution involves modeling the students and their friendships as a graph and then using the Union-Find (Disjoint Set Union, DSU) data structure to efficiently compute the connected components (friend circles) in the graph.

### Approach
1. **Problem Analysis**: The problem requires us to find the number of connected components in an undirected graph where each node represents a student and each edge represents a friendship between two students. The friend circles correspond to these connected components.
2. **Intuition**: The Union-Find data structure is well-suited for this problem because it efficiently handles dynamic connectivity queries and unions. By processing each friendship (edge) and unioning the sets of the two connected students, we can keep track of the connected components.
3. **Algorithm Selection**: We use the Union-Find algorithm with path compression and union by rank optimizations. Path compression flattens the structure of the tree during find operations, making future queries faster. Union by rank attaches the shorter tree under the root of the taller tree to keep the tree balanced, which also optimizes future operations.
4. **Complexity Analysis**: The time complexity for each Union or Find operation is nearly constant, specifically O(α(n)) per operation, where α is the inverse Ackermann function. For all practical purposes, this is O(1). Thus, processing all m edges takes O(m α(n)) time, which is efficient for the given constraints (n and m up to 2·10^5).

### Solution Code
```python
import sys

def main():
    input = sys.stdin.readline
    n, m = map(int, input().split())
    parent = list(range(n + 1))
    rank = [0] * (n + 1)
    comp_count = n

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

    for _ in range(m):
        u, v = map(int, input().split())
        root_u = find(u)
        root_v = find(v)
        if root_u == root_v:
            continue
        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v
        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u
        else:
            parent[root_v] = root_u
            rank[root_u] += 1
        comp_count -= 1

    print(comp_count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: We start by reading the number of students (n) and friendships (m). We initialize each student to be their own parent (representing individual sets) and set their ranks to 0.
2. **Find Function**: The `find` function locates the root of a student's set while applying path compression. This means that during the find operation, all nodes along the path from the student to the root are updated to point directly to the root, flattening the structure for future accesses.
3. **Processing Friendships**: For each friendship (u, v), we find the roots of both students. If they are the same, they are already in the same set; otherwise, we merge the sets using union by rank. The union by rank ensures that the shorter tree is attached under the root of the taller tree, keeping the tree balanced. Each successful union reduces the count of connected components (friend circles) by one.
4. **Output Result**: After processing all friendships, the remaining count of connected components (comp_count) is printed, which represents the number of friend circles.

This approach efficiently handles the problem by leveraging the Union-Find data structure with optimizations, ensuring optimal performance even for large input sizes.