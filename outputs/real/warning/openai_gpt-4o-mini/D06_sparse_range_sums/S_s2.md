To solve the problem of managing parking meter events efficiently, we can utilize a Fenwick Tree (also known as a Binary Indexed Tree). This data structure allows us to perform both point updates and range queries efficiently, which is exactly what we need for this problem.

Here's a breakdown of the approach:

1. **Data Structure**: We'll use a Fenwick Tree to maintain the current state of the parking meters. This allows us to:
   - Update the meter for a specific parking spot in O(log n) time.
   - Query the total amount in a range of meters in O(log n) time.

2. **Input Handling**: We'll read the input values, which include the number of parking spots and the number of events. Each event will either update a parking spot or query the total for a range.

3. **Output**: For each query event, we'll store the result and print it at the end to minimize the number of print operations, which can be a performance bottleneck.

Here’s the complete Python program implementing the above logic:

```python
class FenwickTree:
    def __init__(self, size):
        self.size = size
        self.tree = [0] * (size + 1)

    def update(self, index, delta):
        while index <= self.size:
            self.tree[index] += delta
            index += index & -index

    def query(self, index):
        total = 0
        while index > 0:
            total += self.tree[index]
            index -= index & -index
        return total

    def range_query(self, left, right):
        return self.query(right) - self.query(left - 1)

import sys
input = sys.stdin.read

def main():
    data = input().splitlines()
    n, q = map(int, data[0].split())
    
    fenwick_tree = FenwickTree(n)
    results = []
    
    for i in range(1, q + 1):
        event = data[i].split()
        if event[0] == '1':
            p = int(event[1])
            x = int(event[2])
            fenwick_tree.update(p, x)
        elif event[0] == '2':
            l = int(event[1])
            r = int(event[2])
            total = fenwick_tree.range_query(l, r)
            results.append(total)
    
    print('\n'.join(map(str, results)))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

- **FenwickTree Class**: This class encapsulates the functionality of the Fenwick Tree. It has methods for updating the tree and querying sums.
- **main Function**: This function handles input and processes each event:
  - For an update event (`1 p x`), it updates the meter for spot `p` by `x`.
  - For a query event (`2 l r`), it calculates the total from spot `l` to `r` and stores the result.
- **Output**: Finally, it prints all results for the query events.

### Complexity:
- Each update and query operation runs in O(log n), making the overall complexity O(q log n), which is efficient given the constraints (up to 100,000 events).