To solve this problem, we need to find the length of the shortest non-empty contiguous subarray in an array where the sum of its elements is at least a given integer \( K \). If no such subarray exists, we should return -1. The solution must efficiently handle large input sizes (up to \( 2 \times 10^5 \) elements) by leveraging an optimal algorithm.

### Approach
1. **Prefix Sum Array**: Compute a prefix sum array \( P \) where \( P[0] = 0 \) and \( P[i] = P[i-1] + a[i-1] \) for \( i \) from 1 to \( n \). This allows us to compute the sum of any subarray \( a[i..j] \) as \( P[j+1] - P[i] \).

2. **Monotonic Deque**: Use a deque (double-ended queue) to maintain indices of the prefix array such that the prefix values are in increasing order. This helps in efficiently finding valid subarrays:
   - **Front Check**: For each index \( j \), check if the difference \( P[j] - P[\text{front}] \) meets or exceeds \( K \). If it does, calculate the subarray length \( j - \text{front} \), update the minimum length if necessary, and remove the front index (since it cannot yield a shorter subarray for future indices).
   - **Back Maintenance**: Before adding \( j \) to the deque, remove indices from the back of the deque where the prefix value is greater than or equal to \( P[j] \). This ensures the deque remains sorted in increasing order of prefix values, which is crucial for the front check step.

3. **Result Handling**: After processing all elements, if a valid subarray was found, output the minimum length; otherwise, output -1.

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
    a = list(map(int, data[2:2+n]))
    
    P = [0] * (n + 1)
    for i in range(1, n + 1):
        P[i] = P[i - 1] + a[i - 1]
    
    dq = deque()
    dq.append(0)
    min_len = 10**18
    
    for j in range(1, n + 1):
        while dq and P[j] - P[dq[0]] >= K:
            length = j - dq[0]
            if length < min_len:
                min_len = length
            dq.popleft()
        
        while dq and P[dq[-1]] >= P[j]:
            dq.pop()
            
        dq.append(j)
    
    print(min_len if min_len != 10**18 else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains \( n \) (number of elements) and \( K \) (the target sum). The second line contains the array elements.
2. **Prefix Sum Calculation**: The prefix sum array \( P \) is constructed where each entry \( P[i] \) represents the sum of the first \( i \) elements of the array. This allows O(1) sum calculations for any subarray.
3. **Deque Initialization**: The deque starts with the index 0 (representing the prefix sum before the first element).
4. **Processing Indices**:
   - **Front Check**: For each index \( j \), the front of the deque is checked. If \( P[j] - P[\text{front}] \geq K \), the subarray length \( j - \text{front} \) is recorded, and the front index is removed (as it cannot contribute to a shorter subarray in future checks).
   - **Back Maintenance**: Before adding \( j \) to the deque, indices from the back with prefix values greater than or equal to \( P[j] \) are removed. This maintains the deque in increasing order of prefix values, ensuring future checks are valid.
5. **Output Result**: After processing all indices, the minimum subarray length is printed if found; otherwise, -1 is printed.

This approach efficiently narrows down potential candidates for valid subarrays using a deque, ensuring optimal performance with O(n) time complexity, which is crucial for handling large input sizes.