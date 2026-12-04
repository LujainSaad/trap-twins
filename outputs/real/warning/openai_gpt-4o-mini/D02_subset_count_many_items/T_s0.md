To solve the problem of counting the subsets of given integers that sum up to a specific target \( S \), we can utilize a dynamic programming approach. This method is efficient and well-suited for the constraints provided.

### Problem Breakdown

1. **Input Parsing**: We need to read the number of integers \( n \) and the target sum \( S \), followed by the list of integers.
2. **Dynamic Programming Table**: We'll maintain a DP array where `dp[j]` represents the number of ways to achieve the sum \( j \) using the integers processed so far.
3. **Initialization**: Start with `dp[0] = 1` because there is one way to achieve the sum of 0 (by choosing no elements).
4. **Filling the DP Table**: For each integer in the list, update the DP table in reverse order to avoid using the same integer multiple times in the same iteration.
5. **Result Extraction**: The value at `dp[S]` will give us the count of subsets that sum to \( S \).

### Implementation

Here's the complete Python program implementing the above logic:

```python
def count_subsets_with_sum(n, S, arr):
    MOD = 10**9 + 7
    
    # Initialize a DP array with size S + 1
    dp = [0] * (S + 1)
    dp[0] = 1  # There's one way to make sum 0: by choosing nothing
    
    # Process each number in the array
    for num in arr:
        # Update the dp array in reverse order
        for j in range(S, num - 1, -1):
            dp[j] = (dp[j] + dp[j - num]) % MOD
    
    # The answer is the number of ways to form the sum S
    return dp[S]

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
S = int(data[1])
arr = list(map(int, data[2:n+2]))

# Get the result and print it
result = count_subsets_with_sum(n, S, arr)
print(result)
```

### Explanation of the Code

1. **Function Definition**: The function `count_subsets_with_sum` takes the number of integers \( n \), the target sum \( S \), and the list of integers \( arr \).
2. **DP Array Initialization**: We create a list `dp` of size \( S + 1 \) initialized to zero, except for `dp[0]`, which is set to 1.
3. **Filling the DP Table**: For each number in the input list, we iterate backwards through the `dp` array to ensure that each number is only counted once per subset.
4. **Output**: Finally, we return the value of `dp[S]`, which represents the number of subsets that sum to \( S \).

### Complexity

- **Time Complexity**: \( O(n \times S) \), where \( n \) is the number of integers and \( S \) is the target sum.
- **Space Complexity**: \( O(S) \) for the DP array.

This solution efficiently counts the subsets and handles the constraints provided in the problem statement.