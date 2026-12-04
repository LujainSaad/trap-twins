To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of elements in each subarray is at most a given value \( K \). The solution leverages the properties of prefix sums and a sliding window technique to efficiently compute the result in linear time.

### Approach
1. **Prefix Sum Calculation**: Compute the prefix sums of the array. The prefix sum array \( P \) is constructed such that \( P[0] = 0 \) and \( P[i] = P[i-1] + a[i-1] \) for \( 1 \leq i \leq n \). This allows the sum of any subarray from index \( l \) to \( r \) to be calculated as \( P[r+1] - P[l] \).

2. **Sliding Window Technique**: Use a sliding window approach to count valid subarrays. Maintain a left pointer that moves forward to ensure the condition \( P[r] - P[left] \leq K \) holds for the current right pointer \( r \). The key insight here is that since the array consists of non-negative integers, the prefix sums are non-decreasing. This property allows the left pointer to move only forward, ensuring the algorithm runs in \( O(n) \) time.

3. **Counting Valid Subarrays**: For each right pointer \( r \) (from 1 to \( n \)), adjust the left pointer until the condition \( P[r] - P[left] \leq K \) is satisfied. The number of valid subarrays ending at \( r-1 \) is then \( r - left \), which is added to the total count.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    P = [0] * (n+1)
    for i in range(1, n+1):
        P[i] = P[i-1] + a[i-1]
        
    left = 0
    total_count = 0
    for r in range(1, n+1):
        while left < r and P[r] - P[left] > K:
            left += 1
        total_count += (r - left)
        
    print(total_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the number of elements \( n \), the threshold \( K \), and the array \( a \).
2. **Prefix Sum Array Construction**: The prefix sum array \( P \) is built where each element \( P[i] \) represents the sum of the first \( i \) elements of the array \( a \).
3. **Sliding Window Initialization**: Initialize the left pointer to 0 and the total count of valid subarrays to 0.
4. **Iterating with Right Pointer**: For each right pointer \( r \) (from 1 to \( n \)):
   - **Adjust Left Pointer**: Move the left pointer forward until the sum \( P[r] - P[left] \) is at most \( K \).
   - **Update Count**: The number of valid subarrays ending at \( r-1 \) is \( r - left \), which is added to the total count.
5. **Output Result**: The total count of valid subarrays is printed.

This approach efficiently counts all valid subarrays by leveraging the non-decreasing property of prefix sums and a sliding window technique, ensuring optimal performance with \( O(n) \) time complexity.