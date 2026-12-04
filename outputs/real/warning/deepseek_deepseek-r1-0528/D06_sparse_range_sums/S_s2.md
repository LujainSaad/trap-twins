To solve this problem, we need to efficiently handle two types of events on a sequence of parking meters: adding coins to a specific meter and querying the total coins in a range of meters. Given the constraints where the number of events and parking spots can be as large as 100,000, a naive approach would be too slow. Instead, we use a Fenwick Tree (Binary Indexed Tree) to support both point updates and range sum queries in logarithmic time.

### Approach
1. **Problem Analysis**: The problem involves processing two types of events:
   - **Update Event**: Add a specified number of coins (which could be negative) to a parking meter.
   - **Query Event**: Compute the total coins in a range of parking meters from `l` to `r`.
   
   The challenge is to handle these operations efficiently for large inputs.

2. **Intuition**: The Fenwick Tree is chosen because it allows both point updates and prefix sum queries in O(log n) time. This efficiency is crucial given the constraints (n and q up to 10^5).

3. **Algorithm Selection**: 
   - **Fenwick Tree**: This data structure supports:
     - **Update(index, delta)**: Adds `delta` to the element at `index`.
     - **Query(index)**: Computes the prefix sum from the first element up to `index`.
     - **Range Query(l, r)**: Computes the sum from `l` to `r` as `Query(r) - Query(l-1)`.

4. **Complexity Analysis**:
   - **Initialization**: O(n) time to initialize the tree.
   - **Update Operation**: O(log n) per update.
   - **Query Operation**: O(log n) per query.
   - **Overall Complexity**: O(n + q log n), which is efficient for the given constraints.

### Solution Code
```python
import sys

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
        
    def range_query(self, l, r):
        if l > r:
            return 0
        return self.query(r) - self.query(l - 1)

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    q = int(data[1])
    fenw = Fenw(n)
    index = 2
    output_lines = []
    for _ in range(q):
        event_type = data[index]
        index += 1
        if event_type == '1':
            p = int(data[index])
            x = int(data[index + 1])
            index += 2
            fenw.update(p, x)
        else:
            l = int(data[index])
            r = int(data[index + 1])
            index += 2
            res = fenw.range_query(l, r)
            output_lines.append(str(res))
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `Fenw` class initializes a tree structure with `size + 1` elements (1-indexed).
2. **Update Operation**: The `update` method adds a value `delta` to the specified index and propagates this change to relevant parent nodes in the tree.
3. **Query Operations**: 
   - `query` computes the prefix sum from the first element up to the given index.
   - `range_query` computes the sum of elements between indices `l` and `r` using prefix sums.
4. **Main Function**: 
   - Reads input values and initializes the Fenwick Tree.
   - Processes each event: updates the tree for "1" events and collects results for "2" events.
   - Outputs the results for all query events at once for efficiency.

This approach efficiently handles the dynamic updates and range queries required by the problem, leveraging the logarithmic time complexity of the Fenwick Tree operations.