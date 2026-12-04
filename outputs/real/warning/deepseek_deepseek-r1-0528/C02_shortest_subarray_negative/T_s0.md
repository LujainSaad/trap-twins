To solve this problem, we need to find the length of the shortest non-empty contiguous subarray in an array of integers where the sum of the elements is at least a given integer \( K \). If no such subarray exists, we should return -1. The solution must efficiently handle large input sizes, up to \( 2 \times 10^5 \) elements.

### Approach
1. **Prefix Sum Calculation**: Compute the prefix sum array \( P \) where \( P[0] = 0 \) and \( P[i] = P[i-1] + a[i-1] \) for \( 1 \leq i \leq n \). This allows us to compute the sum of any subarray \( a[i..j] \) as \( P[j+1] - P[i] \).

2. **Deque for Efficient Tracking**: Use a deque to maintain indices of the prefix array such that the prefix sums are in increasing order. This helps in efficiently finding valid subarrays:
   - **Checking Valid Subarrays**: For each index \( j \) in the prefix array, check if the difference between \( P[j] \) and the prefix at the front of the deque \( P[\text{front}] \) is at least \( K \). If so, update the minimum length of the subarray (which is \( j - \text{front} \)) and remove the front element from the deque. Repeat this process until no more valid subarrays starting from the front can be formed with the current \( j \).
   - **Maintaining Increasing Order**: Ensure the deque maintains indices in such a way that their corresponding prefix sums are in increasing order. This is done by removing elements from the end of the deque if their prefix sums are greater than or equal to the current prefix sum \( P[j] \). This step ensures that future checks for valid subarrays can be done efficiently by only considering the front of the deque.

3. **Result Determination**: After processing all elements, if a valid subarray was found, output its length; otherwise, output -1.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    P = [0] * (n+1)
    for i in range(1, n+1):
        P[i] = P[i-1] + a[i-1]
    
    dq = deque()
    ans = n + 1
    
    for j in range(n+1):
        while dq and P[j] - P[dq[0]] >= K:
            i0 = dq.popleft()
            ans = min(ans, j - i0)
            
        while dq and P[dq[-1]] >= P[j]:
            dq.pop()
            
        dq.append(j)
        
    print(ans if ans != n + 1 else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (the target sum). The subsequent values form the array \( a \).

2. **Prefix Sum Array**: The prefix sum array \( P \) is constructed where each element \( P[i] \) represents the sum of the first \( i \) elements of the array \( a \). This allows for efficient subarray sum calculations.

3. **Deque Initialization**: A deque is initialized to store indices of the prefix array. This deque helps in maintaining indices in such a way that their corresponding prefix sums are in increasing order.

4. **Processing Each Index**:
   - **Checking Valid Subarrays**: For each index \( j \), the algorithm checks if the difference between \( P[j] \) and \( P[\text{front of deque}] \) meets or exceeds \( K \). If so, it updates the minimum subarray length and removes the front element. This process repeats until no more valid subarrays can be formed starting from the front elements.
   - **Maintaining Deque Order**: The algorithm ensures the deque remains in increasing order by removing elements from the end if their prefix sums are greater than or equal to the current prefix sum \( P[j] \). This step is crucial for maintaining the efficiency of future checks.

5. **Output Result**: After processing all indices, if a valid subarray was found (i.e., \( ans \) was updated), its length is printed; otherwise, -1 is printed.

This approach efficiently handles the constraints by leveraging prefix sums and a deque to maintain potential candidates for valid subarrays, ensuring optimal performance with a time complexity of \( O(n) \).