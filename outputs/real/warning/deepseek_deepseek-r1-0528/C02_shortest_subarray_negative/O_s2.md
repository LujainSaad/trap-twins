To solve this problem, we need to find the length of the shortest non-empty contiguous subarray whose sum is at least a given integer \( K \). If no such subarray exists, we should return -1. The solution involves efficiently processing the array to determine the minimal length subarray that meets the sum requirement.

### Approach
1. **Prefix Sum Calculation**: Compute the prefix sum array where each element at index \( i \) represents the sum of the array elements from the start up to, but not including, the current element. This helps in quickly calculating the sum of any subarray.
2. **Monotonic Deque for Efficient Tracking**: Use a deque (double-ended queue) to maintain indices of the prefix array such that the prefix sums are in increasing order. This allows us to efficiently find the smallest subarray length that meets the sum condition.
3. **Sliding Window with Deque**: For each element in the prefix array:
   - **Maintain Deque Order**: Ensure the deque remains in increasing order by removing elements from the end that have a prefix sum greater than or equal to the current prefix sum. This ensures that only potential candidates for the minimal length subarray are retained.
   - **Check Valid Subarrays**: For each current index, check from the front of the deque if the difference between the current prefix sum and the prefix sum at the front of the deque meets or exceeds \( K \). If it does, calculate the subarray length (current index minus the front index of the deque) and update the minimal length if this length is smaller. Remove the front element as it won't yield a smaller length in subsequent steps.
4. **Result Handling**: After processing all elements, if a valid subarray was found, output the minimal length; otherwise, output -1.

### Solution Code
```python
from collections import deque
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    prefix = [0] * (n + 1)
    for i in range(1, n + 1):
        prefix[i] = prefix[i - 1] + a[i - 1]
    
    dq = deque()
    dq.append(0)
    min_length = float('inf')
    
    for j in range(1, n + 1):
        while dq and prefix[dq[-1]] >= prefix[j]:
            dq.pop()
        dq.append(j)
        
        while dq and prefix[j] - prefix[dq[0]] >= K:
            current_length = j - dq[0]
            if current_length < min_length:
                min_length = current_length
            dq.popleft()
    
    print(min_length if min_length != float('inf') else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (the target sum). The subsequent values form the array \( a \).
2. **Prefix Sum Array**: The prefix array is constructed such that each element at index \( i \) holds the sum of all elements before \( i \) in the original array. This allows O(1) sum calculations for any subarray.
3. **Deque Initialization**: A deque is initialized with the starting index 0 (representing the prefix sum before the first element).
4. **Processing Each Element**: For each element in the prefix array (from 1 to \( n \)):
   - **Maintaining Deque Order**: The deque is adjusted to maintain indices in increasing order of their prefix sums. This is done by removing indices from the end of the deque if their prefix sums are greater than or equal to the current prefix sum.
   - **Checking Valid Subarrays**: The front of the deque is checked to see if the difference between the current prefix sum and the front index's prefix sum meets or exceeds \( K \). If so, the subarray length (current index minus front index) is compared to the current minimal length, and the front index is removed as it cannot yield a smaller length in future checks.
5. **Output Result**: After processing all elements, the minimal length found is printed. If no valid subarray was found, -1 is printed.

This approach efficiently narrows down potential candidates for the minimal length subarray using a deque to maintain a sliding window of indices, ensuring optimal performance with O(n) time complexity.