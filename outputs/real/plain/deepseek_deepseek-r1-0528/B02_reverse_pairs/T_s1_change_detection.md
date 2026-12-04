Yes, this problem matches a well-known problem called **Reverse Pairs** (LeetCode Problem #493). The Reverse Pairs problem asks for the count of pairs of indices (i, j) such that i < j and nums[i] > 2 * nums[j], which is identical to the problem described here.

### Key Differences:
1. **Constraints**:
   - In the well-known Reverse Pairs problem on LeetCode, the constraint is typically \(1 \leq n \leq 5 \times 10^4\).
   - Here, \(n\) can be up to \(2 \times 10^5\), which is **four times larger** than the LeetCode version. This requires an efficient \(O(n \log n)\) solution to handle the increased input size.

2. **Input Range**:
   - The LeetCode version usually specifies non-negative integers or integers with absolute values up to \(2^{31} - 1\).
   - This problem explicitly allows integers in the range \([-10^9, 10^9]\), including **negative numbers**. The solution must correctly handle negative values and their doubled counterparts during coordinate compression and counting.

### Solution Approach:
The solution uses **coordinate compression** and a **Binary Indexed Tree (BIT)** to efficiently count valid pairs:
1. **Coordinate Compression**: Compress all distinct values from the original array and their doubled counterparts into a sorted list to reduce the range of values.
2. **Binary Indexed Tree**: Traverse the array while maintaining a BIT to track elements seen so far. For each element \(a_j\), compute \(2 \times a_j\), find the count of elements \(\leq 2 \times a_j\) using BIT queries, and update the result with the count of elements \(> 2 \times a_j\) encountered before \(j\).

This approach efficiently handles the larger constraints and negative values while maintaining \(O(n \log n)\) complexity.

```python
import bisect

class BIT:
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
    n = int(input().strip())
    arr = list(map(int, input().split()))
    if n == 0:
        print(0)
        return
    
    S = sorted(set(arr) | set(2 * x for x in arr))
    m = len(S)
    bit = BIT(m)
    res = 0
    
    for j in range(n):
        x = 2 * arr[j]
        r = bisect.bisect_right(S, x)
        count_le = bit.query(r)
        count_gt = j - count_le
        res += count_gt
        
        pos = bisect.bisect_left(S, arr[j])
        rank = pos + 1
        bit.update(rank, 1)
    
    print(res)

if __name__ == "__main__":
    main()
```