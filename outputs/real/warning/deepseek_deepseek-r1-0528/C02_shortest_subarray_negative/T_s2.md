
To solve this problem, we need to find the length of the shortest non-empty contiguous subarray whose sum is at least a given integer \( K \). If no such subarray exists, we should return -1. The solution involves efficiently processing the array to handle the constraints where \( n \) can be as large as \( 2 \times 10^5 \).

### Approach
1. **Prefix Sum Array**: Compute a prefix sum array \( P \) where \( P[0] = 0 \) and \( P[i] = a_0 + a_1 + \ldots + a_{i-1} \). This allows us to compute the sum of any subarray \( a_i \) to \( a_j \) as \( P[j+1] - P[i] \).

2. **Monotonic Deque**: Use a deque (double-ended queue) to maintain indices of the prefix array such that the prefix sums are in increasing order. This helps in efficiently finding valid subarrays where the sum is at least \( K \).

3. **Traversal and Validation**: Traverse the prefix array from left to right. For each index \( j \):
   - **Maintain Deque Order**: Ensure the deque stores indices in increasing order of their corresponding prefix sums. Remove indices from the end of the deque if their prefix sums are greater than or equal to the current prefix sum \( P[j] \).
   - **Check Valid Subarrays**: For each \( j \), check from the front of the deque if the difference \( P[j] - P[\text{front}] \) is at least \( K \). If so, update the minimum subarray length and remove the front index (since any future valid subarray starting at this index would be longer).

4. **Result Handling**: After processing all elements, if a valid subarray was found, output its length; otherwise, output -1.

### Solution Code
```python
import collections

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    P = [0] * (n + 1)
    for i in range(1, n + 1):
        P[i] = P[i-1] + arr[i-1]
        
    dq = collections.deque()
    ans = n + 1
    
    for j in range(n + 1):
        while dq and P[dq[-1]] >= P[j]:
            dq.pop()
            
        while dq and P[j] - P[dq[0]] >= K:
            ans = min(ans, j - dq.popleft())
            
        dq.append(j)
        
    print(-1 if ans == n + 1 else ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Prefix Sum Calculation**: The prefix sum array \( P \) is constructed where each element \( P[i] \) represents the sum of the first \( i \) elements of the original array.
3. **Deque Initialization**: A deque is initialized to store indices of the prefix array. This deque helps in maintaining a monotonic sequence of prefix sums.
4. **Traversal and Deque Maintenance**:
   - For each index \( j \), the deque is adjusted to ensure that the prefix sums of the indices stored are in strictly increasing order. This is done by removing indices from the end of the deque if their prefix sums are not less than the current prefix sum \( P[j] \).
   - The front of the deque is checked to find valid subarrays. If \( P[j] - P[\text{front}] \geq K \), the subarray length \( j - \text{front} \) is a candidate for the answer. The front index is then removed as it cannot yield a shorter valid subarray in future checks.
5. **Result Output**: After processing all elements, if a valid subarray was found (i.e., \( ans \) was updated), its length is printed; otherwise, -1 is printed.

This approach efficiently narrows down potential subarrays using the properties of prefix sums and a monotonic deque, ensuring optimal performance even for large input sizes.