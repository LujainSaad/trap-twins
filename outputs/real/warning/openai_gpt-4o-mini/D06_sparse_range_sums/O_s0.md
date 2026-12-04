To solve the problem of managing an array with two types of operations (updating an element and querying a sum over a range), we can use a data structure that efficiently supports both operations. Given the constraints, a Fenwick Tree (also known as a Binary Indexed Tree) is a suitable choice because it allows us to perform point updates and prefix sum queries in logarithmic time.

Here's a complete Python program that implements this solution:

```python
class FenwickTree:
    def __init__(self, size):
        self.size = size
        self.tree = [0] * (size + 1)  # Fenwick Tree is 1-indexed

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
            # Update operation: "1 p x"
            p, x = query[1], query[2]
            fenwick_tree.add(p, x)
        elif query[0] == 2:
            # Query operation: "2 l r"
            l, r = query[1], query[2]
            result = fenwick_tree.range_sum(l, r)
            output.append(result)
    
    # Print all results for the second type of queries
    print('\n'.join(map(str, output)))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Fenwick Tree Class**: 
   - The `FenwickTree` class is initialized with a given size. It maintains an internal array `tree` to store the cumulative frequencies.
   - The `add` method updates the tree at a specific index by adding a value. It uses the property of the Fenwick Tree to propagate the update.
   - The `sum` method computes the prefix sum up to a given index.
   - The `range_sum` method calculates the sum between two indices by using the prefix sums.

2. **Main Function**:
   - The program reads all input at once for efficiency, especially given the constraints.
   - It initializes the Fenwick Tree and processes each query:
     - For update queries (`1 p x`), it updates the tree at index `p` by adding `x`.
     - For sum queries (`2 l r`), it computes the sum from `l` to `r` using the `range_sum` method and stores the result.
   - Finally, it prints all results for the sum queries.

### Performance:
- The time complexity for each update and query operation is \(O(\log n)\), making the overall complexity for \(q\) queries \(O(q \log n)\), which is efficient given the constraints \(n, q \leq 100,000\).