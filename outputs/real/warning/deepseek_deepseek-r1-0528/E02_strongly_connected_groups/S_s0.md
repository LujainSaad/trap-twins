To solve this problem, we need to determine the number of friend circles in a school where each friend circle is defined as the largest set of students where any two students are connected through a chain of friendships. This problem can be efficiently solved using the Union-Find (Disjoint Set Union, DSU) data structure, which helps in managing and merging sets of elements.

### Approach
1. **Problem Analysis**: The problem involves finding connected components in an undirected graph where each node represents a student and each edge represents a friendship. The goal is to count the number of connected components (friend circles) in the graph.
2. **Intuition**: The Union-Find data structure is suitable here because it efficiently handles dynamic connectivity queries and unions. Each student starts as their own set. For each friendship (edge), we merge the sets of the two students involved. The number of distinct sets remaining after processing all edges gives the number of friend circles.
3. **Algorithm Selection**: We use Union-Find with path compression and union by size to ensure near-constant time complexity per operation. Path compression flattens the structure of the tree during find operations, and union by size attaches the smaller tree under the larger tree to keep the tree shallow.
4. **Complexity Analysis**: The time complexity is O(m α(n)), where α is the inverse Ackermann function, which is nearly constant for practical purposes. Here, n is the number of students and m is the number of friendships. The space complexity is O(n) for storing parent and size arrays.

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
    size = [1] * (n+1)
    count = n
    
    def find(x):
        root = x
        while root != parent[root]:
            root = parent[root]
        while x != root:
            nxt = parent[x]
            parent[x] = root
            x = nxt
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
        if size[ru] < size[rv]:
            parent[ru] = rv
            size[rv] += size[ru]
        else:
            parent[rv] = ru
            size[ru] += size[rv]
        count -= 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start by reading the input values for the number of students (n) and friendships (m). Each student is initially their own parent, and each set has a size of 1. The initial count of friend circles is `n` (each student is a separate circle).
2. **Find Function**: The `find` function uses path compression to efficiently determine the root of a node. It first finds the root and then compresses the path from the node to the root by making each node point directly to the root.
3. **Processing Friendships**: For each friendship, we find the roots of the two students. If they are the same, they are already in the same circle; otherwise, we merge the smaller set into the larger set and decrement the circle count.
4. **Output**: After processing all friendships, the remaining count of distinct sets (circles) is printed.

This approach efficiently handles the dynamic merging of sets and ensures optimal performance even for large inputs.