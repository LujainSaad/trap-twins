To solve this problem, we need to find the length of the shortest non-empty contiguous subarray whose sum is at least a given integer \( K \). The solution involves efficiently processing the array to handle both positive and negative numbers while maintaining optimal performance for large input sizes.

### Approach
1. **Prefix Sum Calculation**: Compute the prefix sum array where each element at index \( i \) represents the sum of the array elements from the start up to, but not including, the current element. This helps in quickly calculating the sum of any subarray.
2. **Monotonic Deque for Efficient Tracking**: Use a deque (double-ended queue) to maintain indices of the prefix array in such a way that the prefix sums are in non-decreasing order. This allows us to efficiently find valid subarrays by leveraging the properties of the deque.
3. **Sliding Window with Deque**: For each element in the prefix array, we:
   - **Maintain the Deque**: Ensure the deque remains in non-decreasing order by removing elements from the end that have a higher prefix sum than the current element. This ensures that the smallest prefix sums are towards the front of the deque.
   - **Check Valid Subarrays**: For the current element, check from the front of the deque to find indices where the difference between the current prefix and the deque's front prefix is at least \( K \). If found, calculate the subarray length and update the minimum length found so far. Remove these indices from the front as they are no longer needed for future checks (since any future valid subarray would be longer).

### Solution Code
```python
import collections

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    prefix = [0] * (n+1)
    for i in range(1, n+1):
        prefix[i] = prefix[i-1] + arr[i-1]
    
    dq = collections.deque()
    dq.append(0)
    min_length = float('inf')
    
    for j in range(1, n+1):
        while dq and prefix[dq[-1]] > prefix[j]:
            dq.pop()
        dq.append(j)
        
        while dq and prefix[dq[0]] <= prefix[j] - K:
            i0 = dq.popleft()
            min_length = min(min_length, j - i0)
            
    if min_length == float('inf'):
        print(-1)
    else:
        print(min_length)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Prefix Sum Array**: The prefix sum array is constructed where each element at index \( i \) holds the sum of the first \( i \) elements of the original array. This allows for O(1) sum calculations of any subarray.
3. **Deque Initialization**: The deque starts with the initial prefix sum index (0) to handle subarrays starting from the first element.
4. **Processing Each Element**:
   - **Maintaining Deque Order**: For each subsequent element, the deque is adjusted to maintain non-decreasing order of prefix sums. This is done by removing elements from the end of the deque that have a higher prefix sum than the current element.
   - **Checking Valid Subarrays**: The front of the deque is checked for indices where the difference between the current prefix sum and the deque's front prefix sum is at least \( K \). If found, the subarray length (current index minus deque's front index) is recorded, and the front index is removed as it cannot contribute to shorter subarrays in the future.
5. **Output Result**: After processing all elements, the shortest subarray length found is printed. If no valid subarray is found, -1 is printed.

This approach efficiently narrows down potential subarrays using the deque to maintain a sliding window of candidate indices, ensuring optimal performance even for large input sizes.