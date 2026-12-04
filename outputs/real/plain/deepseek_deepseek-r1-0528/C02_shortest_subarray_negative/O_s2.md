To solve this problem, we need to find the length of the shortest non-empty contiguous subarray whose sum is at least a given integer \( K \). If no such subarray exists, we should return -1. The solution involves efficiently processing the input array to determine the minimal length subarray meeting the sum condition.

### Approach
1. **Prefix Sum Array**: Compute a prefix sum array \( P \) where \( P[0] = 0 \) and \( P[i] \) is the sum of the first \( i \) elements of the array. This allows us to compute the sum of any subarray \( a_i \ldots a_j \) as \( P[j] - P[i] \).

2. **Monotonic Deque**: Use a deque to maintain indices of the prefix array such that the prefix sums are in increasing order. This helps in efficiently finding the smallest subarray length that meets the sum condition.
   - **Maintaining the Deque**: For each new index \( j \), remove indices from the end of the deque where the prefix sum is greater than or equal to \( P[j] \). This ensures that the deque remains in increasing order, which is crucial for the efficiency of the algorithm.
   - **Checking Valid Subarrays**: For each \( j \), check from the front of the deque to find indices \( i \) such that \( P[j] - P[i] \geq K \). The smallest valid subarray length for \( j \) is \( j - i \). Update the answer with the minimal such length encountered.

3. **Complexity Analysis**: The algorithm processes each element exactly once for both the deque operations (insertion and removal), leading to an overall time complexity of \( O(n) \). The space complexity is \( O(n) \) due to the storage of the prefix array and the deque.

### Solution Code
```python
import collections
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
    
    dq = collections.deque()
    dq.append(0)
    ans = float('inf')
    
    for j in range(1, n + 1):
        while dq and P[dq[-1]] >= P[j]:
            dq.pop()
        dq.append(j)
        
        while dq and P[j] - P[dq[0]] >= K:
            ans = min(ans, j - dq[0])
            dq.popleft()
            
    print(-1 if ans == float('inf') else ans)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (the target sum). The next \( n \) values form the array \( a \).

2. **Prefix Sum Calculation**: The prefix sum array \( P \) is constructed where each entry \( P[i] \) represents the sum of the array elements from the start up to (but not including) the \( i \)-th element. This allows O(1) sum calculations for any subarray.

3. **Deque Initialization**: A deque is initialized with the starting index 0 (representing the empty prefix sum).

4. **Processing Each Element**:
   - **Maintaining Deque Order**: For each subsequent index \( j \), the deque is adjusted to maintain increasing order of prefix sums by removing indices from the end where the prefix sum is not less than the current prefix sum \( P[j] \).
   - **Checking Valid Subarrays**: The front of the deque is checked to find indices \( i \) such that the subarray sum \( P[j] - P[i] \) meets or exceeds \( K \). The minimal subarray length \( j - i \) is recorded if it improves the current answer.

5. **Output Result**: After processing all elements, the minimal subarray length is printed if found; otherwise, -1 is printed indicating no valid subarray exists.

This approach efficiently narrows down potential candidates for the minimal subarray by leveraging the properties of the prefix sums and a deque to maintain relevant indices, ensuring optimal performance.