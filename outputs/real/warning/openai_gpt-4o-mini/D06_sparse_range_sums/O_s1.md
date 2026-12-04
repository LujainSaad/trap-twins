To solve the problem of maintaining an array and processing two types of queries efficiently, we can utilize a Fenwick Tree (also known as a Binary Indexed Tree). This data structure allows us to perform both point updates and prefix sum queries in logarithmic time, which is suitable given the constraints.

Here's a complete Python program that implements this solution:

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
    output = []
    
    for i in range(1, q + 1):
        query = list(map(int, data[i].split()))
        if query[0] == 1:
            # Update operation
            p, x = query[1], query[2]
            fenwick_tree.add(p, x)
        elif query[0] == 2:
            # Sum operation
            l, r = query[1], query[2]
            result = fenwick_tree.range_sum(l, r)
            output.append(result)
    
    # Print all results for sum queries
    print('\n'.join(map(str, output)))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Fenwick Tree Class**: 
   - The `FenwickTree` class is initialized with a size and contains methods for adding values and calculating sums.
   - The `add` method updates the tree at a specific index.
   - The `sum` method computes the prefix sum up to a given index.
   - The `range_sum` method computes the sum between two indices by leveraging the prefix sums.

2. **Main Function**:
   - The input is read all at once for efficiency, especially given the potentially large size of input.
   - The first line is parsed to get `n` (size of the array) and `q` (number of queries).
   - A `FenwickTree` instance is created to manage the updates and queries.
   - Each query is processed in a loop:
     - For type `1 p x`, we update the Fenwick Tree at index `p` by adding `x`.
     - For type `2 l r`, we compute the sum from index `l` to `r` and store the result.
   - Finally, all results from the sum queries are printed at once.

### Complexity:
- Each update and sum operation runs in O(log n), making the overall complexity O(q log n), which is efficient for the given constraints (up to 100,000 queries).