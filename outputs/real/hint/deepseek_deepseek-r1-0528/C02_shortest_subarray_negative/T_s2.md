To solve this problem, we need to find the length of the shortest non-empty contiguous subarray whose sum is at least a given integer \( K \). If no such subarray exists, we should return -1. The solution involves efficiently processing the input array to determine the minimal length subarray meeting the sum condition.

### Approach
1. **Prefix Sum Array**: Compute a prefix sum array where each element at index \( i \) represents the sum of the array elements from the start up to (but not including) index \( i \). This helps in calculating the sum of any subarray in constant time.
2. **Monotonic Deque**: Utilize a deque (double-ended queue) to maintain indices of the prefix sum array such that the prefix sums are in increasing order. This allows efficient checking of potential subarrays.
3. **Sliding Window with Deque**: Iterate through the prefix sum array. For each element:
   - **Check Front of Deque**: If the prefix sum at the front of the deque satisfies \( \text{prefix}[i] \leq \text{prefix}[j] - K \), calculate the subarray length \( j - i \) and update the minimal length if this subarray is shorter. Remove the front element as it won't yield a better solution for subsequent indices.
   - **Maintain Deque Order**: Ensure the deque remains in increasing order by removing elements from the back that have a prefix sum greater than or equal to the current prefix sum. This ensures future checks are efficient.
4. **Result Handling**: After processing all elements, if a valid subarray was found, output its length; otherwise, output -1.

### Solution Code
```python
import collections

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    prefix = [0] * (n + 1)
    for i in range(1, n + 1):
        prefix[i] = prefix[i - 1] + a[i - 1]
    
    dq = collections.deque()
    dq.append(0)
    min_length = 10**18
    
    for j in range(1, n + 1):
        while dq and prefix[dq[0]] <= prefix[j] - K:
            i_index = dq.popleft()
            current_length = j - i_index
            if current_length < min_length:
                min_length = current_length
                
        while dq and prefix[dq[-1]] >= prefix[j]:
            dq.pop()
            
        dq.append(j)
        
    print(-1 if min_length == 10**18 else min_length)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Prefix Sum Calculation**: The prefix sum array is constructed to allow quick sum calculations of any subarray. The element at index \( i \) in the prefix array is the sum of the first \( i \) elements of the original array.
3. **Deque Initialization**: The deque starts with the initial index 0 (representing the start of the prefix array).
4. **Processing Each Index**:
   - **Front Check**: For each index \( j \), the front of the deque is checked. If the prefix sum at the front index \( i \) satisfies \( \text{prefix}[i] \leq \text{prefix}[j] - K \), the subarray from \( i \) to \( j-1 \) has a sum of at least \( K \). The length \( j - i \) is compared to the current minimal length.
   - **Maintaining Order**: Elements from the back of the deque are removed if their prefix sums are greater than or equal to the current prefix sum. This ensures the deque remains in increasing order, which is crucial for efficiency.
5. **Result Output**: After processing all indices, the minimal length is printed if found; otherwise, -1 is printed.

This approach efficiently narrows down potential subarrays using a deque to maintain relevant indices, ensuring optimal performance with a time complexity of \( O(n) \).