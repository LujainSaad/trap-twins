This problem is indeed a well-known one, matching **LeetCode 862: Shortest Subarray with Sum at Least K**. The problem statement, constraints, and solution approach are identical.

### Key Similarities
1. **Objective**: Find the shortest non-empty contiguous subarray with sum ≥ K.
2. **Constraints**:
   - Array length up to \( 10^5 \) (LeetCode) vs \( 2 \times 10^5 \) (this problem).
   - Elements range: \(-10^5 \leq a_i \leq 10^5\).
   - \( K \) range: \( 1 \leq K \leq 10^9 \).
3. **Solution Approach**: Both require:
   - Prefix sums to compute subarray sums.
   - A monotonic deque to efficiently find valid subarrays in \( O(n) \) time.

### Differences
There are **no differences** in the problem formulation. The constraints in this problem (\( n \leq 2 \times 10^5 \)) are slightly higher than LeetCode's (\( n \leq 10^5 \)), but the optimal solution (monotonic deque) handles both scales efficiently.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    P = [0] * (n + 1)
    for i in range(1, n + 1):
        P[i] = P[i - 1] + a[i - 1]
    
    dq = deque()
    dq.append(0)
    min_len = float('inf')
    
    for j in range(1, n + 1):
        while dq and P[j] - P[dq[0]] >= K:
            min_len = min(min_len, j - dq[0])
            dq.popleft()
        
        while dq and P[j] <= P[dq[-1]]:
            dq.pop()
            
        dq.append(j)
    
    print(min_len if min_len != float('inf') else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Prefix Sum Array**: Computes cumulative sums to enable \( O(1) \) subarray sum queries.
2. **Monotonic Deque**:
   - **Front Check**: For each index \( j \), checks if \( P[j] - P[\text{front}] \geq K \). If true, calculates subarray length \( j - \text{front} \) (a candidate for the shortest subarray) and removes the front index (as it cannot yield shorter subarrays in the future).
   - **Back Maintenance**: Before adding \( j \), removes indices from the back where \( P[\text{back}] \geq P[j] \). This maintains the deque in increasing order of prefix values, ensuring future front checks are valid.
3. **Result**: Outputs the shortest subarray length found, or \(-1\) if none exist.

This approach efficiently handles the constraints with \( O(n) \) time complexity, leveraging the deque to minimize unnecessary checks.