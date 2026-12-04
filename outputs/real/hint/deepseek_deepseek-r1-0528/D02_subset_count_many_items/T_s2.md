To solve this problem, we need to count the number of subsets of given positive integers that sum up to exactly a target value \( S \). The solution involves dynamic programming to efficiently compute the number of valid subsets without resorting to brute-force methods, which would be computationally infeasible for larger inputs.

### Approach
1. **Problem Analysis**: The problem requires counting subsets of indices from a list of integers such that their elements sum exactly to \( S \). Given constraints (n ≤ 100, S ≤ 10^5), a dynamic programming approach is suitable.
2. **Dynamic Programming Setup**: We use a 1D array `dp` where `dp[j]` represents the number of subsets that sum to `j`. Initialize `dp[0] = 1` because there's exactly one subset (the empty subset) that sums to 0.
3. **Iterate Through Elements**: For each number in the input array, update the `dp` array in reverse order (from \( S \) down to the current number). This ensures each number is only considered once per subset.
4. **Modulo Operation**: Since the result can be very large, all operations are performed modulo \( 10^9 + 7 \).
5. **Optimization**: Before processing, check if the total sum of all elements is less than \( S \). If so, output 0 immediately since no subset can sum to \( S \).

### Solution Code
```python
import sys

mod = 10**9 + 7

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    S_val = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    total = sum(arr)
    if total < S_val:
        print(0)
        return
        
    S = S_val
    dp = [0] * (S + 1)
    dp[0] = 1
    
    for num in arr:
        if num > S:
            continue
        for j in range(S, num - 1, -1):
            new_val = dp[j] + dp[j - num]
            if new_val >= mod:
                new_val -= mod
            dp[j] = new_val
            
    print(dp[S])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Total Sum Check**: The total sum of the array elements is computed. If this sum is less than \( S \), the answer is 0 because no subset can sum to \( S \).
3. **Dynamic Programming Initialization**: The `dp` array is initialized with zeros, except `dp[0]` which is set to 1 (the empty subset sums to 0).
4. **Processing Elements**: For each element in the array, if the element is larger than \( S \), it is skipped. Otherwise, the `dp` array is updated in reverse order (from \( S \) down to the element value) to avoid reusing the same element multiple times in a single iteration.
5. **Modulo Handling**: During each update, if the new value exceeds \( 10^9 + 7 \), it is adjusted by subtracting the modulus to keep numbers manageable.
6. **Output Result**: The value `dp[S]` gives the number of subsets that sum to \( S \), printed as the result.

This approach efficiently computes the solution using dynamic programming with optimizations to handle large numbers and constraints effectively.