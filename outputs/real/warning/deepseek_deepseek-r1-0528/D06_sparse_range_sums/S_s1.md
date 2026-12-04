To solve this problem, we need to efficiently handle two types of operations on an array of parking meters: updating the coins in a specific meter and querying the total coins in a range of meters. Given the constraints where the number of operations and the size of the array can be as large as 100,000, a naive approach with linear time complexity for each query would be too slow. Instead, we use a Fenwick Tree (Binary Indexed Tree) to achieve logarithmic time complexity for both updates and queries.

### Approach
1. **Problem Analysis**: The problem involves processing two types of events:
   - **Update Event ("1 p x")**: Add `x` coins to the meter at position `p`.
   - **Query Event ("2 l r")**: Compute the sum of coins in meters from position `l` to `r`.

2. **Data Structure Selection**: The Fenwick Tree is chosen because it supports both point updates and range sum queries in O(log n) time per operation, which is efficient for large input sizes.

3. **Fenwick Tree Operations**:
   - **Update**: For an update at index `i`, propagate the change to all relevant nodes in the tree by moving upwards (adding the least significant bit).
   - **Query**: For a prefix sum up to index `i`, accumulate values by moving downwards (subtracting the least significant bit). The range sum from `l` to `r` is computed as the difference between the prefix sums at `r` and `l-1`.

4. **Handling Indices**: The tree is 1-indexed to match the problem's parking spot numbering. The query for `l-1` when `l` is 1 naturally returns 0, simplifying the range sum calculation.

### Solution Code
```python
class Fenw:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)
    
    def update(self, index, delta):
        i = index
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i
            
    def query(self, index):
        s = 0
        i = index
        while i:
            s += self.tree[i]
            i -= i & -i
        return s

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    q = int(data[1])
    fenw = Fenw(n)
    index = 2
    output_lines = []
    for _ in range(q):
        op = data[index]
        index += 1
        if op == '1':
            p = int(data[index])
            x = int(data[index + 1])
            index += 2
            fenw.update(p, x)
        else:
            l = int(data[index])
            r = int(data[index + 1])
            index += 2
            res = fenw.query(r) - fenw.query(l - 1)
            output_lines.append(str(res))
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `Fenw` class initializes a tree structure with `n + 1` elements (1-indexed) to represent parking meters, all starting at 0 coins.
2. **Update Operation**: The `update` method adjusts the value at a specific index and propagates this change to all affected parent nodes in the tree by incrementing the index by its least significant bit.
3. **Query Operation**: The `query` method computes the prefix sum up to a given index by summing values from all relevant child nodes, decrementing the index by its least significant bit until it reaches zero.
4. **Main Function**: The `main` function reads input, processes each event, and for each query event, computes the range sum by subtracting the prefix sum at `l-1` from the prefix sum at `r`. The results are collected and printed at the end for efficiency.

This approach efficiently handles the large input sizes by leveraging the logarithmic time complexity of Fenwick Tree operations, ensuring optimal performance for both updates and queries.