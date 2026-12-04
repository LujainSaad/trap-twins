This problem is identical to the well-known **"Shortest Subarray with Sum at Least K"** (LeetCode #862). There are no differences in the problem statement, constraints, or requirements compared to the classic version. The solution involves efficiently finding the minimal-length contiguous subarray with sum ≥ K in an array that may contain negative numbers.

### Key Characteristics of the Problem:
1. **Input**: Array of integers (positive/negative) + integer K
2. **Output**: Length of shortest non-empty contiguous subarray with sum ≥ K (or -1 if none exists)
3. **Constraints**: 
   - n ≤ 200,000
   - K ≤ 10⁹
   - |aᵢ| ≤ 10⁵

### Solution Approach
The standard solution uses:
1. **Prefix Sums**: To compute cumulative sums for subarray calculations
2. **Monotonic Deque**: To maintain candidate starting indices in increasing order of prefix sums, enabling efficient O(n) processing

### Solution Code
```python
from collections import deque
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]
    
    dq = deque()
    dq.append(0)
    min_len = float('inf')
    
    for j in range(1, n + 1):
        while dq and prefix[j] - prefix[dq[0]] >= K:
            min_len = min(min_len, j - dq[0])
            dq.popleft()
        
        while dq and prefix[j] <= prefix[dq[-1]]:
            dq.pop()
            
        dq.append(j)
    
    print(min_len if min_len != float('inf') else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Prefix Array**: Computes cumulative sums to quickly calculate subarray sums.
2. **Deque Initialization**: Starts with index 0 to represent the empty prefix.
3. **Iterate Through Array**:
   - **Check Valid Subarrays**: For each ending index `j`, pops from the deque's front while the subarray sum (from `dq[0]` to `j`) meets/exceeds `K`, updating the minimal length.
   - **Maintain Monotonicity**: Pops from the deque's back to keep prefix sums strictly increasing, ensuring future checks are valid.
4. **Result**: Outputs the minimal subarray length found or -1 if no valid subarray exists.

This approach efficiently handles negative numbers and achieves O(n) time complexity using the deque's monotonic properties.