To solve this problem, we need to efficiently handle two types of operations on an array representing parking meters: updating a specific meter's coin count and querying the sum of coins in a range of meters. Given the constraints where the number of operations and parking spots can be as large as 100,000, a naive approach would be too slow. Instead, we use a Fenwick Tree (Binary Indexed Tree) to achieve logarithmic time complexity for both update and query operations.

### Approach
1. **Problem Analysis**: The problem involves processing two types of events:
   - **Update Event**: Add a specified number of coins (which could be negative) to a parking meter.
   - **Query Event**: Compute the total coins in a range of parking meters from `l` to `r`.
   
   The challenge is to handle these operations efficiently given the large constraints (up to 100,000 operations and spots).

2. **Intuition**: A Fenwick Tree is chosen because it supports both point updates and range sum queries in logarithmic time, which is optimal for this problem. The tree structure allows us to:
   - **Update**: Adjust the value at a specific index and propagate this change to relevant parent nodes.
   - **Query**: Compute the prefix sum up to an index, enabling range sums by subtracting prefix sums.

3. **Algorithm Selection**: The Fenwick Tree is implemented with two primary functions:
   - **update(i, delta)**: Adds `delta` to the element at index `i` and updates all affected parent nodes.
   - **query(i)**: Computes the prefix sum from index 1 to `i`.
   
   For a range query from `l` to `r`, the result is obtained by `query(r) - query(l-1)`.

4. **Complexity Analysis**: Both the update and query operations run in O(log n) time per operation. With `q` operations, the total time complexity is O(q log n), which is efficient for the given constraints.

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
        while i:
            s += fenw[i]
            i -= i & -i
        return s
        
    index = 2
    output_lines = []
    for _ in range(q):
        event_type = data[index]
        index += 1
        if event_type == '1':
            p = int(data[index])
            x = int(data[index + 1])
            index += 2
            update(p, x)
        else:
            l = int(data[index])
            r = int(data[index + 1])
            index += 2
            res = query(r) - query(l - 1)
            output_lines.append(str(res))
    
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The program reads the number of parking spots `n` and the number of events `q`. It initializes a Fenwick Tree (`fenw`) of size `n+1` (1-indexed).
2. **Update Operation**: For each update event ("1 p x"), the function `update(p, x)` is called. This function adjusts the value at index `p` by `x` and propagates the change to all relevant parent nodes in the tree.
3. **Query Operation**: For each query event ("2 l r"), the program computes the sum from `l` to `r` by subtracting the prefix sum up to `l-1` from the prefix sum up to `r` using the `query` function. The `query` function traverses the tree to accumulate the sum from the root down to the specified index.
4. **Efficiency**: The Fenwick Tree ensures that each update and query operation is handled in logarithmic time relative to the number of spots, making the solution efficient for large inputs. The results of all query events are collected and printed at the end.

This approach efficiently handles the dynamic updates and range queries required by the problem, leveraging the Fenwick Tree for optimal performance.