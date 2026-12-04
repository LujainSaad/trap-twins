To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the element at index i is greater than twice the element at index j. Given the constraints, a brute-force approach would be infeasible for large inputs. Instead, we use a combination of coordinate compression and a Binary Indexed Tree (Fenwick Tree) to efficiently count the valid pairs.

### Approach
1. **Coordinate Compression**: 
   - The values in the array and their doubled counterparts can be very large (up to ±10^9). To handle this, we first collect all distinct values from the original array and their doubled values. We then sort and map these distinct values to a compressed range of indices (1 to m, where m is the number of distinct values). This reduces the problem size significantly.

2. **Binary Indexed Tree (BIT)**:
   - We use a BIT to maintain the frequency of elements processed so far. The BIT allows efficient point updates and prefix sum queries in logarithmic time.
   - For each element `arr[j]` in the array, we compute `x = 2 * arr[j]`. Using binary search, we find the position `r` in the compressed list where `x` would be inserted to maintain sorted order. This position `r` helps us determine how many elements processed before `j` are less than or equal to `x`.
   - The number of valid pairs where `arr[i] > 2 * arr[j]` for `i < j` is then given by `j - count_le`, where `count_le` is the count of elements less than or equal to `x` in the BIT.
   - We update the BIT with the current element `arr[j]` after processing it.

### Solution Code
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

### Explanation
1. **Coordinate Compression**:
   - We start by reading the input values and creating a set `S` that includes all elements from the original array and their doubled values. This set is then sorted to form a compressed list of distinct values.

2. **Binary Indexed Tree (BIT)**:
   - The BIT is initialized with a size equal to the number of distinct values in `S`. The BIT supports two operations: `update` to increment the frequency count of a value, and `query` to retrieve the prefix sum of frequencies up to a certain index.

3. **Processing Elements**:
   - For each element `arr[j]` in the array:
     - Compute `x = 2 * arr[j]`.
     - Use binary search (`bisect_right`) to find the position `r` in the sorted list `S` where `x` would be inserted. This position `r` indicates the count of elements in `S` that are less than or equal to `x`.
     - Query the BIT to get the count of elements processed so far (i.e., before index `j`) that are less than or equal to `x` (`count_le`).
     - The number of valid pairs where `arr[i] > 2 * arr[j]` for `i < j` is `j - count_le`, which is added to the result.
     - Update the BIT with the current element `arr[j]` to include it in future queries.

4. **Output the Result**:
   - After processing all elements, the result, which is the total count of valid pairs, is printed.

This approach efficiently handles the constraints by leveraging coordinate compression and BIT operations to reduce the problem's complexity to O(n log n), making it suitable for large inputs.