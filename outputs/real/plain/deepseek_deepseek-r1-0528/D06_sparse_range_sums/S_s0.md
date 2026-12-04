
To solve this problem, we need to efficiently handle two types of events on an array representing parking meters: updating the coin count of a specific parking spot and querying the total coins in a range of parking spots. Given the constraints where the number of events and parking spots can be as large as 100,000, a naive approach with linear time per query would be too slow. Instead, we use a Fenwick Tree (Binary Indexed Tree) to support both point updates and range sum queries in logarithmic time.

### Approach
1. **Problem Analysis**: The problem involves processing two types of events:
   - **Update Event (1 p x)**: Add `x` coins to parking spot `p`.
   - **Query Event (2 l r)**: Compute the sum of coins in parking spots from `l` to `r` inclusive.
   
   The challenge is to handle these operations efficiently for large inputs (up to 100,000 events and spots).

2. **Data Structure Selection**: The Fenwick Tree is chosen because it allows both point updates and range sum queries in O(log n) time per operation, which is optimal for this problem's constraints.

3. **Fenwick Tree Operations**:
   - **Update**: For an update at index `i`, we add the delta to the tree at `i` and propagate the change to all affected parent nodes by incrementing the index by the least significant bit (LSB).
   - **Query**: To compute the prefix sum up to index `i`, we traverse the tree from `i` down to 0, summing values at each step by decrementing the index by its LSB.

4. **Handling Queries**: For a range query from `l` to `r`, the result is obtained by computing the difference between the prefix sums at `r` and `l-1`.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.readline().split()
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
        
    output_lines = []
    for _ in range(q):
        event = sys.stdin.readline().split()
        if event[0] == '1':
            p = int(event[1])
            x = int(event[2])
            update(p, x)
        else:
            l = int(event[1])
            r = int(event[2])
            total = query(r) - query(l - 1)
            output_lines.append(str(total))
            
    sys.stdout.write("\n".join(output_lines))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The program starts by reading the number of parking spots `n` and the number of events `q`. The Fenwick Tree `tree` is initialized to store sums for indices 1 to `n`.
2. **Update Function**: The `update` function adds a value `delta` to the tree at index `i` and propagates this change to all relevant parent nodes by adjusting the index using its least significant bit.
3. **Query Function**: The `query` function computes the prefix sum from index 1 to `i` by traversing the tree from `i` down to 0, summing values at each step.
4. **Processing Events**: For each event:
   - **Update Event**: The program updates the specified parking spot with the given coins.
   - **Query Event**: The program computes the sum of coins in the specified range using the prefix sums and stores the result.
5. **Output**: After processing all events, the results of the query events are printed in sequence.

This approach efficiently handles the large input size constraints by leveraging the logarithmic time complexity of Fenwick Tree operations for both updates and queries.