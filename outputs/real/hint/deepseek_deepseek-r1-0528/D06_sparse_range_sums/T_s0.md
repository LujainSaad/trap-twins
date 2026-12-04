To solve this problem, we need to efficiently handle two types of queries on an initially zero-filled array of size `n` (which can be as large as 10^9) with up to 10^5 queries. The queries involve point updates and range sum queries. Given the constraints, a traditional array or even a Fenwick tree or segment tree that covers the entire array is infeasible due to memory limitations. Instead, we leverage coordinate compression and a Fenwick tree (Binary Indexed Tree) to manage only the indices that are either updated or queried.

### Approach
1. **Coordinate Compression**: 
   - Collect all distinct indices that appear in any update (type "1 p x") or any range query (type "2 l r"). This reduces the problem size from potentially 10^9 indices to at most 300,000 distinct indices (since each query contributes up to 2 indices and each update contributes 1).
   - Sort these distinct indices and map each to a compressed index (0-based or 1-based) for efficient access.

2. **Fenwick Tree (Binary Indexed Tree)**:
   - Initialize a Fenwick tree over the compressed indices. The Fenwick tree supports efficient point updates and prefix sum queries, which can be used to compute range sums.
   - For each update query ("1 p x"), map the original index `p` to its compressed index and update the Fenwick tree at that position by adding `x`.
   - For each range query ("2 l r"), map the original indices `l` and `r` to their positions in the compressed array. The sum of the subarray from `l` to `r` is computed as the difference between the prefix sums up to `r` and up to `l-1` in the compressed array.

3. **Handling Queries**:
   - Process each query in order. For range queries, use binary search to find the smallest compressed index greater than or equal to `l` and the largest compressed index less than or equal to `r`. If no such indices exist, the sum is zero. Otherwise, compute the sum using the Fenwick tree's prefix sum functionality.

### Solution Code
```python
import sys
import bisect

class Fenw:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (self.n + 1)
    
    def update(self, index, delta):
        while index <= self.n:
            self.tree[index] += delta
            index += index & -index
            
    def query(self, index):
        s = 0
        while index:
            s += self.tree[index]
            index -= index & -index
        return s

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    q = int(data[1])
    queries = []
    coords = set()
    index_ptr = 2
    
    for _ in range(q):
        t = data[index_ptr]
        index_ptr += 1
        if t == '1':
            p = int(data[index_ptr])
            index_ptr += 1
            x = int(data[index_ptr])
            index_ptr += 1
            queries.append((1, p, x))
            coords.add(p)
        else:
            l = int(data[index_ptr])
            index_ptr += 1
            r = int(data[index_ptr])
            index_ptr += 1
            queries.append((2, l, r))
            coords.add(l)
            coords.add(r)
    
    comp_sorted = sorted(coords)
    m = len(comp_sorted)
    coord_to_index = {coord: idx for idx, coord in enumerate(comp_sorted)}
    
    fenw = Fenw(m)
    output_lines = []
    
    for query in queries:
        if query[0] == 1:
            p, x = query[1], query[2]
            idx_comp = coord_to_index[p]
            fenw.update(idx_comp + 1, x)
        else:
            l, r = query[1], query[2]
            left_idx = bisect.bisect_left(comp_sorted, l)
            right_idx = bisect.bisect_right(comp_sorted, r) - 1
            
            if left_idx > right_idx:
                output_lines.append("0")
            else:
                total = fenw.query(right_idx + 1) - fenw.query(left_idx)
                output_lines.append(str(total))
    
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (size of the array) and `q` (number of queries).
2. **Processing Queries**: Each query is processed to collect distinct indices (from updates and range queries) into a set `coords`.
3. **Coordinate Compression**: The distinct indices are sorted and mapped to compressed indices (0-based) for efficient access in the Fenwick tree.
4. **Fenwick Tree Operations**:
   - **Updates**: For each point update ("1 p x"), the compressed index of `p` is found, and the Fenwick tree is updated at this index (adjusted to 1-based) by adding `x`.
   - **Range Queries**: For each range query ("2 l r"), the compressed indices for `l` and `r` are found using binary search. The sum of the subarray from `l` to `r` is computed as the difference between the prefix sums at these compressed indices. If no indices fall within the range, the sum is zero.
5. **Output**: Results for range queries are collected and printed at the end.

This approach efficiently handles the large array size by focusing only on relevant indices and leveraging the Fenwick tree for logarithmic time updates and range sum queries. The overall complexity is O(q log m), where `m` is the number of distinct indices (up to 300,000).