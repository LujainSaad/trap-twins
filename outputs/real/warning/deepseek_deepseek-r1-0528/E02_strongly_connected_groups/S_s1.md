To solve this problem, we need to determine the number of friend circles in a school where each friend circle is defined as the largest set of students where any two students are connected through a chain of friendships. This problem can be efficiently solved using the Union-Find (Disjoint Set Union, DSU) data structure, which helps in managing and merging sets of elements.

### Approach
1. **Problem Analysis**: The problem involves finding connected components in an undirected graph where each node represents a student, and each edge represents a friendship between two students. The goal is to count the number of connected components (friend circles) in the graph.
2. **Intuition**: The Union-Find data structure is suitable for this problem because it efficiently handles dynamic connectivity queries and unions. Each student starts as their own set. For each friendship (edge), we merge the sets of the two students involved. After processing all friendships, the number of distinct sets (connected components) gives the number of friend circles.
3. **Algorithm Selection**: We use the Union-Find algorithm with path compression and union by rank optimizations. Path compression flattens the structure of the tree during find operations, ensuring future queries are faster. Union by rank attaches the shorter tree to the root of the taller tree, keeping the tree shallow and operations efficient.
4. **Complexity Analysis**: The time complexity for each Union or Find operation is nearly constant, O(α(n)), where α is the inverse Ackermann function, which grows very slowly. For all m operations (edges), the total time complexity is O(m α(n)), which is efficient for the given constraints (n and m up to 2·10^5).

### Solution Code
```python
import sys

def main():
    data = sys.stdin.readline().split()
    if not data:
        print(0)
        return
    n = int(data[0])
    m = int(data[1])
    parent = list(range(n))
    rank = [0] * n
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

    for _ in range(m):
        data_edge = sys.stdin.readline().split()
        u = int(data_edge[0]) - 1
        v = int(data_edge[1]) - 1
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

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: We start by reading the number of students (n) and friendships (m). Each student is initially their own parent (representing their own set), and the rank (height of the tree) for each is initialized to 0.
2. **Find Function**: The `find` function locates the root of a student's set while applying path compression. This means during the find operation, the path from the student to their root is flattened, making future queries faster.
3. **Processing Friendships**: For each friendship, we find the roots of the two students. If they are the same, they are already in the same set; otherwise, we merge the sets. The union operation uses the rank to decide the parent to maintain a balanced tree structure. If ranks are equal, one tree is attached to the other, and the rank of the new root is incremented.
4. **Count Maintenance**: The count of friend circles starts at `n` (each student is initially their own circle). Each successful union operation reduces the count by one, as two circles merge into one.
5. **Output**: After processing all friendships, the remaining count represents the number of distinct friend circles, which is printed as the result.

This approach efficiently handles the problem by leveraging Union-Find with optimizations, ensuring optimal performance even for large input sizes.