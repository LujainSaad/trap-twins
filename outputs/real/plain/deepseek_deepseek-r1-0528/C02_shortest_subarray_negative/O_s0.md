To solve this problem, we need to find the length of the shortest non-empty contiguous subarray in a given array of integers where the sum of the subarray elements is at least a given integer \( K \). If no such subarray exists, we should return -1.

### Approach
1. **Prefix Sum Calculation**: Compute the prefix sum array where each element at index \( i \) represents the sum of the array elements from the start up to (but not including) the current index. This helps in efficiently calculating the sum of any subarray.
2. **Sliding Window with Deque**: Utilize a deque (double-ended queue) to maintain indices of the prefix sum array such that the prefix sums are in increasing order. This allows us to efficiently find the smallest subarray length that meets the sum condition.
3. **Iterate and Check**: For each element in the prefix sum array, append its index to the deque. Then, check from the front of the deque to see if the difference between the current prefix sum and the prefix sum at the front of the deque meets or exceeds \( K \). If it does, calculate the subarray length (current index minus the front index of the deque) and update the minimum length found so far. Remove the front element as it is no longer needed for future checks (since any future subarray including it would be longer).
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
    ans = float('inf')
    
    for j in range(1, n + 1):
        dq.append(j)
        while dq and prefix[dq[0]] <= prefix[j] - K:
            i0 = dq.popleft()
            ans = min(ans, j - i0)
    
    print(ans if ans != float('inf') else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (the target sum). The subsequent values form the array \( a \).
2. **Prefix Sum Array**: The prefix sum array is constructed where each entry at index \( i \) is the sum of all elements before \( i \) in the original array. This allows O(1) sum calculations for any subarray.
3. **Deque Initialization**: A deque is initialized with the starting index 0 (representing the prefix sum before the first element).
4. **Processing Each Element**: For each subsequent element (from 1 to \( n \)):
   - The current index is appended to the deque.
   - The front of the deque is checked to see if the difference between the current prefix sum and the front's prefix sum meets or exceeds \( K \). If it does, the subarray length (current index minus front index) is recorded, and the front index is removed (since any future subarrays including it would be longer).
5. **Output Result**: After processing, if a valid subarray was found (i.e., \( ans \) was updated), its length is printed; otherwise, -1 is printed.

This approach efficiently narrows down potential subarrays using the properties of the prefix sum and a deque to maintain relevant indices, ensuring optimal performance even for large input sizes.