To solve this problem, we need to find the length of the shortest non-empty contiguous subarray in an array of integers where the sum of the subarray is at least a given integer \( K \). If no such subarray exists, we should return -1.

### Approach
1. **Prefix Sum Array**: Compute the prefix sum array \( P \) where \( P[0] = 0 \) and \( P[i] = a_0 + a_1 + \ldots + a_{i-1} \) for \( 1 \leq i \leq n \). This allows us to compute the sum of any subarray \( a_i \) to \( a_{j-1} \) as \( P[j] - P[i] \).

2. **Monotonic Deque**: Use a deque to maintain indices of the prefix sum array such that the prefix sums are in increasing order. This helps in efficiently finding the smallest \( j - i \) where \( P[j] - P[i] \geq K \).

3. **Sliding Window with Deque**: Iterate through each element in the prefix sum array:
   - **Front Check**: For each \( j \), while the deque is not empty and \( P[j] - P[\text{front}] \geq K \), update the answer with \( j - \text{front} \) (since this gives a valid subarray length) and pop the front of the deque. This is because the front index will not yield a better (shorter) subarray for future \( j \) values.
   - **Back Maintenance**: While the deque is not empty and the prefix sum at the back of the deque is greater than or equal to the current prefix sum \( P[j] \), pop the back. This ensures that the deque remains in increasing order, which is crucial for the front check to work correctly.
   - **Append Current Index**: After maintaining the deque's order, append the current index \( j \) to the deque.

4. **Result Handling**: After processing all elements, if no valid subarray was found (i.e., the answer remains the initial large value), output -1. Otherwise, output the smallest subarray length found.

### Solution Code
```python
from collections import deque
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(-1)
        return
    
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    P = [0] * (n + 1)
    for i in range(1, n + 1):
        P[i] = P[i - 1] + a[i - 1]
        
    d = deque()
    d.append(0)
    ans = float('inf')
    
    for j in range(1, n + 1):
        while d and P[j] - P[d[0]] >= K:
            ans = min(ans, j - d[0])
            d.popleft()
            
        while d and P[d[-1]] >= P[j]:
            d.pop()
            
        d.append(j)
        
    print(ans if ans != float('inf') else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Prefix Sum Calculation**: The prefix sum array \( P \) is constructed to facilitate quick sum calculations of any subarray.
3. **Deque Initialization**: The deque starts with the initial prefix sum index 0.
4. **Iterating Through Indices**: For each index \( j \) (from 1 to \( n \)):
   - **Front Check**: The while loop checks if the difference between the current prefix sum \( P[j] \) and the prefix sum at the front of the deque meets or exceeds \( K \). If so, it updates the answer with the subarray length \( j - \text{front index} \) and removes the front index.
   - **Back Maintenance**: The while loop ensures the deque maintains increasing order of prefix sums by removing indices from the back where the prefix sum is not smaller than the current prefix sum.
   - **Appending Current Index**: The current index \( j \) is added to the deque to be considered in subsequent checks.
5. **Output Result**: After processing all indices, the smallest valid subarray length is printed if found; otherwise, -1 is printed.

This approach efficiently narrows down potential candidates for the shortest subarray by leveraging the properties of the prefix sum array and maintaining a deque that optimizes the search for valid subarrays. The complexity is \( O(n) \) as each index is processed exactly once.