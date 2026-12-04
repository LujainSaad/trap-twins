To solve this problem, we need to efficiently handle two types of queries on an initially zero-filled array: point updates and range sum queries. Given the constraints (array size and number of queries up to 10^5), a naive approach with O(n) per range query would be too slow. Instead, we use a Fenwick Tree (Binary Indexed Tree) which allows both point updates and range sum queries in O(log n) time per operation.

### Approach
1. **Fenwick Tree (Binary Indexed Tree)**: This data structure is chosen for its efficiency in handling point updates and prefix sum queries. The tree is built on the principle that each node stores the sum of a specific range of elements, allowing logarithmic time complexity for both updates and queries.
2. **Initialization**: The array starts with all zeros, so the Fenwick Tree is initialized to zeros as well.
3. **Processing Queries**:
   - **Update Query ("1 p x")**: Add `x` to the element at position `p`. This involves updating the Fenwick Tree at position `p` and all relevant parent nodes.
   - **Range Sum Query ("2 l r")**: Compute the sum of elements from `l` to `r` by calculating the difference between the prefix sums at `r` and `l-1`.
4. **Efficiency**: Each update and query operation runs in O(log n) time, making the overall complexity O(q log n), which is optimal for the given constraints.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    q = int(data[1])
    tree = [0] * (n + 1)
    
    def update(i, delta):
        while i <= n:
            tree[i] += delta
            i += i & -i
            
    def query(i):
        s = 0
        while i:
            s += tree[i]
            i -= i & -i
        return s
        
    index = 2
    results = []
    for _ in range(q):
        t = data[index]
        index += 1
        if t == '1':
            p = int(data[index])
            x = int(data[index + 1])
            index += 2
            update(p, x)
        else:
            l = int(data[index])
            r = int(data[index + 1])
            index += 2
            res = query(r) - query(l - 1)
            results.append(str(res))
    
    print("\n".join(results))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints. The first two values are the array size `n` and the number of queries `q`.
2. **Fenwick Tree Setup**: The tree is initialized as a list of zeros with size `n+1` (1-indexed).
3. **Update Function (`update`)**: When an update query is encountered, the function adds the value `x` to the element at position `p` and propagates this change up the tree to all relevant parent nodes by adjusting indices using the least significant bit (i & -i).
4. **Query Function (`query`)**: For a range sum query, the function computes the prefix sum from the start of the array up to index `i` by traversing the tree downwards, again using the least significant bit to move to the next node.
5. **Processing Queries**: The input is processed in sequence. For each update query, the tree is updated. For each range sum query, the result is computed as the difference between prefix sums at the range endpoints and stored for output.
6. **Output**: Results for all range sum queries are printed at the end, each on a separate line.

This approach efficiently handles the operations within the problem constraints, leveraging the Fenwick Tree for optimal performance.