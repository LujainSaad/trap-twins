Here's a complete Python program that solves the problem of counting the subsets of indices whose elements add up to exactly a given target sum \( S \). The program uses dynamic programming to efficiently compute the number of valid subsets.

```python
def count_subsets_with_sum(n, S, arr):
    MOD = 10**9 + 7
    
    # Create a DP array where dp[i] will be the number of ways to get sum i
    dp = [0] * (S + 1)
    dp[0] = 1  # There's one way to get sum 0: use the empty subset
    
    # Process each number in the array
    for num in arr:
        # Update the dp array from back to front to avoid using the same number multiple times
        for j in range(S, num - 1, -1):
            dp[j] = (dp[j] + dp[j - num]) % MOD
    
    return dp[S]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    S = int(data[1])
    arr = list(map(int, data[2:n + 2]))
    
    result = count_subsets_with_sum(n, S, arr)
    print(result)
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into manageable parts. The first two values are \( n \) (the number of integers) and \( S \) (the target sum). The subsequent values are the integers themselves.

2. **Dynamic Programming Array**: A list `dp` is initialized where `dp[i]` represents the number of ways to achieve the sum \( i \) using the integers provided. The size of this list is \( S + 1 \) to accommodate sums from 0 to \( S \).

3. **Base Case**: `dp[0]` is set to 1 because there is exactly one way to achieve the sum of 0: by using the empty subset.

4. **Filling the DP Array**: For each number in the input array, the program updates the `dp` array in reverse order (from \( S \) down to the current number). This ensures that each number is only used once per subset.

5. **Output**: Finally, the program prints the value of `dp[S]`, which contains the count of subsets that sum to \( S \), modulo \( 10^9 + 7 \).

### Complexity:
- **Time Complexity**: \( O(n \times S) \), where \( n \) is the number of integers and \( S \) is the target sum.
- **Space Complexity**: \( O(S) \) for the DP array. 

This approach is efficient given the constraints and will work within the provided limits.