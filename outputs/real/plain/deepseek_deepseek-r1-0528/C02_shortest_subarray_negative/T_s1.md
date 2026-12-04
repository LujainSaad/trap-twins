To solve this problem, we need to find the length of the shortest non-empty contiguous subarray whose sum is at least a given integer \( K \). If no such subarray exists, we should return -1. The solution involves efficiently processing the array to determine the minimal length subarray meeting the sum condition.

### Approach
1. **Prefix Sum Array**: Compute the prefix sum array \( P \) where \( P[i] \) represents the sum of the first \( i \) elements of the array. This allows us to compute the sum of any subarray \( a_i \ldots a_{j-1} \) as \( P[j] - P[i] \).

2. **Monotonic Deque**: Use a deque (double-ended queue) to maintain indices of the prefix array such that the prefix sums are in increasing order. This helps in efficiently finding valid subarrays. The deque starts with the initial index 0 (prefix sum 0).

3. **Processing Indices**: For each index \( j \) (from 1 to \( n \)):
   - **Maintain Deque Order**: Remove indices from the back of the deque if their prefix sums are greater than or equal to the current prefix sum \( P[j] \). This ensures that the deque remains in increasing order of prefix sums, which is crucial for the next step.
   - **Check Valid Subarrays**: Check from the front of the deque for indices \( i \) such that \( P[j] - P[i] \geq K \). For each valid \( i \), compute the subarray length \( j - i \) and update the minimum length found. Remove \( i \) from the deque since it will not yield a shorter subarray for future \( j \).

4. **Result Handling**: After processing all indices, if a valid subarray was found, output the minimal length; otherwise, output -1.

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
    
    P = [0] * (n+1)
    for i in range(1, n+1):
        P[i] = P[i-1] + arr[i-1]
        
    dq = deque()
    dq.append(0)
    ans = 10**18
    
    for j in range(1, n+1):
        while dq and P[dq[-1]] >= P[j]:
            dq.pop()
        dq.append(j)
        
        while dq and P[j] - P[dq[0]] >= K:
            i0 = dq.popleft()
            length = j - i0
            if length < ans:
                ans = length
                
    if ans == 10**18:
        print(-1)
    else:
        print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Prefix Sum Calculation**: The prefix sum array \( P \) is constructed where each entry \( P[i] \) is the sum of elements from the start of the array up to (but not including) the \( i \)-th element.
3. **Deque Initialization**: The deque starts with index 0, representing the initial prefix sum (0).
4. **Processing Each Index**:
   - **Maintaining Deque Order**: For each index \( j \), indices at the back of the deque with prefix sums greater than or equal to \( P[j] \) are removed. This ensures the deque remains in strictly increasing order of prefix sums.
   - **Checking Valid Subarrays**: The front of the deque is checked for indices \( i \) such that \( P[j] - P[i] \geq K \). Each valid \( i \) provides a subarray length \( j - i \), and the minimal such length is recorded. The index \( i \) is then removed from the deque as it cannot yield a shorter subarray for future indices.
5. **Output Result**: After processing all indices, the minimal subarray length is printed if found; otherwise, -1 is printed.

This approach efficiently processes the array in \( O(n) \) time by leveraging the properties of the prefix sum array and a monotonic deque to maintain valid candidate indices. The space complexity is \( O(n) \) for storing the prefix sums and deque.