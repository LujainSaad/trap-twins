To solve this problem, we need to efficiently handle two types of queries on an initially zero-filled array of size `n`: updating a specific position with a given value and querying the sum of elements in a specified range. Given the constraints where `n` can be as large as \(10^9\) and the number of queries `q` can be up to \(10^5\), a direct approach using an array of size `n` is infeasible due to memory limitations. Instead, we leverage the sparsity of the updates and queries by using coordinate compression and a Fenwick Tree (Binary Indexed Tree) for efficient point updates and range sum queries.

### Approach
1. **Problem Analysis**: The array starts with all zeros. The queries involve either updating a single position or querying the sum of a range. The challenge lies in efficiently handling these operations without explicitly storing the entire array, especially since `n` can be very large.
2. **Coordinate Compression**: Since the number of distinct indices involved in updates and queries is limited (up to \(3 \times 10^5\) in the worst case), we collect all these indices, sort them, and map each original index to a compressed index in a smaller array.
3. **Fenwick Tree**: We use a Fenwick Tree to maintain prefix sums over the compressed indices. This allows us to perform point updates and range sum queries in logarithmic time relative to the number of distinct indices.
4. **Processing Queries**: For each update query, we find the compressed index of the position and update the Fenwick Tree. For each range sum query, we determine the compressed indices of the range boundaries and compute the sum using the Fenwick Tree.

### Solution Code
```python
import sys
import bisect

class Fenw:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (self.n + 1)
    
    def update(self, index, delta):
        i = index + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i
            
    def query_prefix(self, index):
        if index < 0:
            return 0
        i = index + 1
        s = 0
        while i:
            s += self.tree[i]
            i -= i & -i
        return s
    
    def query_range(self, l, r):
        if l > r:
            return 0
        return self.query_prefix(r) - self.query_prefix(l - 1)

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    q = int(data[1])
    queries = []
    index_set = set()
    ptr = 2
    for _ in range(q):
        t = data[ptr]
        ptr += 1
        if t == '1':
            p = int(data[ptr])
            ptr += 1
            x = int(data[ptr])
            ptr += 1
            queries.append(('1', p, x))
            index_set.add(p)
        else:
            l = int(data[ptr])
            ptr += 1
            r = int(data[ptr])
            ptr += 1
            queries.append(('2', l, r))
            index_set.add(l)
            index_set.add(r)
            
    comp = sorted(index_set)
    m = len(comp)
    fenw = Fenw(m)
    
    output_lines = []
    for query in queries:
        if query[0] == '1':
            p = query[1]
            x = query[2]
            idx = bisect.bisect_left(comp, p)
            fenw.update(idx, x)
        else:
            l = query[1]
            r = query[2]
            low_idx = bisect.bisect_left(comp, l)
            high_idx = bisect.bisect_right(comp, r) - 1
            if low_idx > high_idx:
                output_lines.append("0")
            else:
                s = fenw.query_range(low_idx, high_idx)
                output_lines.append(str(s))
                
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints.
2. **Collecting Indices**: We process each query to collect all distinct indices involved in updates or range boundaries. This helps in reducing the problem size through coordinate compression.
3. **Coordinate Compression**: The collected indices are sorted and mapped to a compressed array, allowing us to handle the large original array size efficiently.
4. **Fenwick Tree Operations**: 
   - **Update**: For each update query, the corresponding compressed index is found, and the Fenwick Tree is updated with the given value.
   - **Range Query**: For each range sum query, the compressed indices of the range boundaries are determined. The sum is computed using the Fenwick Tree's range query functionality, which efficiently calculates the sum of values between two compressed indices.
5. **Output**: The results of range sum queries are collected and printed at the end.

This approach efficiently handles the sparse updates and queries by leveraging coordinate compression and the logarithmic time complexity of Fenwick Tree operations, making it suitable for large input sizes.