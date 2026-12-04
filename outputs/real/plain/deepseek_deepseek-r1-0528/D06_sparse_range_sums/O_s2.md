
To solve this problem, we need to efficiently handle multiple queries on an array that starts with all zeros. The queries include point updates and range sum queries. Given the constraints (n and q up to 10^5), a naive approach with O(n) per query would be too slow. Instead, we use a Fenwick Tree (Binary Indexed Tree) to achieve O(log n) time complexity for both updates and queries.

### Approach
1. **Problem Analysis**: The problem involves processing two types of queries on an initially zero-filled array:
   - **Update Query ("1 p x")**: Add `x` to the element at position `p`.
   - **Range Sum Query ("2 l r")**: Compute the sum of elements from index `l` to `r` inclusive.
   
2. **Intuition**: For efficient range sum queries and point updates, the Fenwick Tree is ideal. It allows both operations in logarithmic time, which is crucial given the problem constraints.

3. **Algorithm Selection**: 
   - **Fenwick Tree**: This data structure supports:
     - **Update**: Incrementing a value at a specific index in O(log n) time.
     - **Prefix Sum Query**: Computing the sum of elements from the start up to an index in O(log n) time. The range sum from `l` to `r` can then be derived as the difference between prefix sums at `r` and `l-1`.

4. **Complexity Analysis**:
   - **Initialization**: O(n) to set up the Fenwick Tree.
   - **Update Query**: O(log n) per query.
   - **Range Sum Query**: O(log n) per query.
   - **Overall Complexity**: O(n + q log n), which is efficient for the given constraints.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    q = int(data[1])
    fenw = [0] * (n + 1)
    
    def update(i, delta):
        while i <= n:
            fenw[i] += delta
            i += i & -i
            
    def query(i):
        s = 0
        while i > 0:
            s += fenw[i]
            i -= i & -i
        return s
            
    index = 2
    output_lines = []
    for _ in range(q):
        t = data[index]; index += 1
        if t == '1':
            p = int(data[index]); index += 1
            x = int(data[index]); index += 1
            update(p, x)
        else:
            l = int(data[index]); index += 1
            r = int(data[index]); index += 1
            res = query(r) - query(l - 1)
            output_lines.append(str(res))
            
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints.
2. **Fenwick Tree Setup**: The tree is initialized as a list of zeros with size `n+1` (1-indexed).
3. **Update Function**: 
   - `update(i, delta)` adds `delta` to the element at position `i` and propagates the change through the tree by updating all relevant indices (using `i += i & -i` to move to the next index in the tree).
4. **Query Function**: 
   - `query(i)` computes the prefix sum from index 1 to `i` by summing values from all relevant indices (using `i -= i & -i` to move to the parent index).
5. **Processing Queries**:
   - For each "1 p x" query, update the tree at position `p` with value `x`.
   - For each "2 l r" query, compute the range sum as `query(r) - query(l-1)` and store the result.
6. **Output**: Results for all range sum queries are printed at the end, each on a new line.

This approach efficiently handles the problem requirements by leveraging the Fenwick Tree for optimal performance.