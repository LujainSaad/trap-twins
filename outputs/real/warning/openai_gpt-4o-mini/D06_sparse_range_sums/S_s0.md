To solve the problem of managing parking meter updates and queries efficiently, we can utilize a data structure that allows for both point updates and range queries. A Fenwick Tree (also known as a Binary Indexed Tree) is a suitable choice for this task due to its efficient operations.

Here's a complete Python program that implements the solution using a Fenwick Tree:

```python
class FenwickTree:
    def __init__(self, size):
        self.size = size
        self.tree = [0] * (size + 1)

    def add(self, index, value):
        while index <= self.size:
            self.tree[index] += value
            index += index & -index

    def sum(self, index):
        total = 0
        while index > 0:
            total += self.tree[index]
            index -= index & -index
        return total

    def range_sum(self, left, right):
        return self.sum(right) - self.sum(left - 1)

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
            fenwick_tree.add(p, x)
        elif event[0] == '2':
            l = int(event[1])
            r = int(event[2])
            total = fenwick_tree.range_sum(l, r)
            results.append(total)

    print('\n'.join(map(str, results)))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Fenwick Tree Class**:
   - The `FenwickTree` class is initialized with a size and creates an internal list to store the tree values.
   - The `add` method updates the tree at a specific index by adding a value, propagating the change upwards in the tree.
   - The `sum` method computes the prefix sum from the start up to a given index.
   - The `range_sum` method calculates the sum between two indices by using the prefix sums.

2. **Main Function**:
   - The program reads all input at once for efficiency, especially given the constraints.
   - It initializes the Fenwick Tree for `n` parking spots.
   - It processes each event:
     - For an update event (`1 p x`), it updates the parking meter at spot `p` by `x`.
     - For a query event (`2 l r`), it calculates the total coins in meters from spot `l` to `r` and stores the result.
   - Finally, it prints all results for the query events.

### Complexity:
- Each update and query operation is performed in O(log n) time, making the overall complexity O(q log n), which is efficient given the constraints.