This problem is known as the **"Shortest Subarray with Sum at Least K"** (Leetcode #862). The solution involves finding the minimal length of a contiguous subarray whose sum is at least \( K \), allowing for negative values in the array.

### Key Differences from the Well-Known Problem:
1. **Problem Statement**: 
   - The problem is identical to Leetcode #862. Both require finding the shortest contiguous subarray with a sum of at least \( K \), handling negative numbers efficiently.

2. **Constraints**:
   - The constraints here (\( 1 \leq n \leq 2 \cdot 10^5 \), \( 1 \leq K \leq 10^9 \), and \( -10^5 \leq a_i \leq 10^5 \)) are similar to Leetcode #862, ensuring the solution must be efficient (\( O(n) \) time).

3. **Input/Output Format**:
   - The input format is slightly different: Leetcode problems typically receive inputs via function parameters, whereas here input is read from standard input.
   - Output is written to standard output, and the program must handle input parsing.

### Solution Approach
1. **Prefix Sum Array**: Compute prefix sums to efficiently calculate subarray sums.
2. **Monotonic Deque**: Use a deque to maintain indices of the prefix array such that the prefix sums are in increasing order. This helps in efficiently finding valid subarrays.
3. **Sliding Window Check**: For each index, check from the front of the deque for valid subarrays (sum ≥ \( K \)), updating the minimal length found.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        print(-1)
        return
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    P = [0] * (n + 1)
    for i in range(1, n + 1):
        P[i] = P[i - 1] + arr[i - 1]
        
    dq = deque()
    dq.append(0)
    ans = float('inf')
    
    for j in range(1, n + 1):
        while dq and P[dq[-1]] >= P[j]:
            dq.pop()
        dq.append(j)
        
        while dq and P[j] - P[dq[0]] >= K:
            i0 = dq.popleft()
            length = j - i0
            if length < ans:
                ans = length
                
    print(ans if ans != float('inf') else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Prefix Sum Calculation**: The prefix sum array `P` is constructed where `P[i]` is the sum of the first `i` elements of the array.
3. **Deque Initialization**: The deque starts with index `0` to represent the initial prefix sum (0).
4. **Processing Indices**:
   - **Maintaining Deque Order**: For each index `j`, indices at the back of the deque with prefix sums greater than or equal to `P[j]` are removed. This ensures the deque remains in strictly increasing order.
   - **Checking Valid Subarrays**: The front of the deque is checked for indices `i` such that `P[j] - P[i] >= K`. Each valid `i` provides a subarray length `j - i`, and the minimal length is recorded. The index `i` is then removed from the deque as it cannot yield a shorter subarray for future indices.
5. **Output Result**: After processing all indices, the minimal subarray length is printed if found; otherwise, `-1` is printed.

This approach efficiently processes the array in \( O(n) \) time using a monotonic deque to maintain valid candidate indices, leveraging prefix sums for subarray sum calculations. The space complexity is \( O(n) \) for storing prefix sums and the deque.