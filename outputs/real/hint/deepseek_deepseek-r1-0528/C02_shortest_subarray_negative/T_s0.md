To solve this problem, we need to find the length of the shortest non-empty contiguous subarray whose sum is at least a given integer \( K \). If no such subarray exists, we should return -1. The challenge lies in efficiently processing the array, especially considering that the array can contain negative numbers, which complicates the use of simple sliding window techniques.

### Approach
1. **Prefix Sum Calculation**: Compute the prefix sums of the array. The prefix sum at index \( i \) (denoted as `prefix[i]`) is the sum of the array elements from the start up to, but not including, the element at position \( i \). This helps in efficiently calculating the sum of any subarray.

2. **Coordinate Compression**: Since the prefix sums can be very large (both positive and negative), we compress the range of these values into a smaller, sorted list of unique values. This allows us to use a Fenwick Tree (or Binary Indexed Tree) for efficient range maximum queries.

3. **Fenwick Tree for Maximum Index Tracking**: We use a Fenwick Tree to keep track of the maximum indices corresponding to the compressed prefix sums. The Fenwick Tree supports two operations:
   - **Update**: Insert or update the index for a given compressed prefix sum.
   - **Query**: Retrieve the maximum index for any prefix sum that is less than or equal to a specified value.

4. **Iterate and Query**: For each position in the prefix sum array (from 1 to \( n \)):
   - Calculate the target value \( X = \text{prefix}[j] - K \).
   - Use binary search to find the largest compressed prefix sum that is less than or equal to \( X \).
   - Query the Fenwick Tree to get the maximum index \( i \) such that \( \text{prefix}[i] \leq X \). The length of the subarray from \( i \) to \( j-1 \) is \( j - i \).
   - Track the minimum valid subarray length encountered during the iteration.

5. **Result Handling**: After processing all elements, if a valid subarray was found, output its length; otherwise, output -1.

### Solution Code
```python
import bisect

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    prefix = [0] * (n+1)
    for i in range(1, n+1):
        prefix[i] = prefix[i-1] + a[i-1]
    
    comp = sorted(set(prefix))
    m = len(comp)
    
    fenw = [-10**18] * (m+1)
    
    def fenw_update(i, val):
        idx = i + 1
        while idx <= m:
            if val > fenw[idx]:
                fenw[idx] = val
            idx += idx & -idx
            
    def fenw_query(i):
        res = -10**18
        idx = i + 1
        while idx > 0:
            if fenw[idx] > res:
                res = fenw[idx]
            idx -= idx & -idx
        return res
        
    idx0 = bisect.bisect_left(comp, prefix[0])
    fenw_update(idx0, 0)
    
    ans = 10**18
    for j in range(1, n+1):
        X = prefix[j] - K
        pos_in_comp = bisect.bisect_right(comp, X) - 1
        if pos_in_comp >= 0:
            res_index = fenw_query(pos_in_comp)
            if res_index != -10**18:
                length_candidate = j - res_index
                if length_candidate < ans:
                    ans = length_candidate
                    
        idx_cur = bisect.bisect_left(comp, prefix[j])
        fenw_update(idx_cur, j)
        
    print(-1 if ans == 10**18 else ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Prefix Sum Calculation**: The prefix array is constructed such that `prefix[i]` holds the sum of the first \( i \) elements of the input array. This allows the sum of any subarray from index \( i \) to \( j \) to be computed as `prefix[j+1] - prefix[i]`.

2. **Coordinate Compression**: The unique values in the prefix array are sorted to form a compressed list. This reduces the range of values we need to handle, making it feasible to use a Fenwick Tree for efficient queries.

3. **Fenwick Tree Operations**: The Fenwick Tree is initialized to track the maximum indices associated with each compressed prefix sum. The `fenw_update` function updates the tree with new indices, while `fenw_query` retrieves the maximum index for any prefix sum up to a given value.

4. **Iteration and Query Processing**: For each position \( j \) in the prefix array:
   - The target value \( X \) is computed as `prefix[j] - K`.
   - Binary search locates the largest compressed prefix sum \( \leq X \).
   - The Fenwick Tree is queried to find the maximum index \( i \) such that `prefix[i]` is \( \leq X \). The subarray length \( j - i \) is then considered for the minimum length.
   - The current prefix sum and index \( j \) are updated in the Fenwick Tree for future queries.

5. **Result Output**: After processing all elements, the smallest valid subarray length is printed. If no valid subarray is found, -1 is printed.

This approach efficiently handles the problem constraints by leveraging prefix sums, coordinate compression, and Fenwick Tree operations to achieve an \( O(n \log n) \) solution.