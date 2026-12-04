
To solve this problem, we need to determine the number of friend circles in a school where each friend circle is defined as the largest set of students where any two students are connected through a chain of friendships. The solution involves modeling the students and their friendships as a graph and then identifying the connected components in this graph.

### Approach
1. **Problem Analysis**: The problem can be reduced to finding the number of connected components in an undirected graph. Each student is a node, and each friendship is an edge connecting two nodes. The friend circles correspond to the connected components of this graph.
2. **Algorithm Selection**: We use the **Union-Find (Disjoint Set Union, DSU)** data structure to efficiently manage and merge sets of connected students. This structure supports two primary operations:
   - **Find**: Determines the root (representative) of a node's set.
   - **Union**: Merges two sets if their roots are different.
3. **Optimization**: To ensure efficiency, especially given the constraints (up to 200,000 students and friendships), we implement:
   - **Path Compression**: This flattens the structure of the tree during `find` operations, ensuring future queries are faster.
   - **Union by Rank**: This merges the smaller tree into the larger one during `union` operations to keep the tree shallow, optimizing future operations.
4. **Complexity Analysis**: Both `find` and `union` operations are nearly constant time per operation due to path compression and union by rank. The overall complexity is approximately O(m α(n)), where α is the inverse Ackermann function, which is effectively constant for practical purposes.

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
    parent = list(range(n + 1))
    rank = [0] * (n + 1)
    comp_count = n

    def find(x):
        nodes = []
        while parent[x] != x:
            nodes.append(x)
            x = parent[x]
        root = x
        for node in nodes:
            parent[node] = root
        return root

    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index + 1])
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
        comp_count -= 1

    print(comp_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start by reading the input values for the number of students (n) and friendships (m). Each student is initially their own parent (representing their own set), and the rank for each is set to 0.
2. **Find Function**: The `find` function uses path compression. It traces the path from a node to its root and updates each node's parent to point directly to the root, reducing the depth of the tree for future operations.
3. **Processing Friendships**: For each friendship (u, v), we find the roots of both nodes. If they are the same, the nodes are already in the same set. Otherwise, we merge the sets using union by rank: the tree with the smaller rank is attached to the tree with the larger rank. If ranks are equal, one tree is attached to the other, and the rank of the new root is incremented.
4. **Counting Components**: The variable `comp_count` starts at `n` (each student is initially a separate component). Each successful union operation decreases `comp_count` by 1. After processing all friendships, `comp_count` holds the number of connected components (friend circles).
5. **Output**: The final value of `comp_count` is printed, representing the number of friend circles in the school.

This approach efficiently handles the constraints by leveraging the Union-Find data structure with optimizations, ensuring optimal performance even for large inputs.