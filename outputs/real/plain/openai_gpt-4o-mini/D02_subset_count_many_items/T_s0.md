Here's a complete Python program that solves the problem of counting the subsets of given integers that sum up to a specified target. The program uses dynamic programming to efficiently compute the number of valid subsets.

```python
def count_subsets_with_sum(n, S, arr):
    MOD = 10**9 + 7
    
    # Create a DP array to store the count of subsets for each possible sum
    dp = [0] * (S + 1)
    dp[0] = 1  # There's one way to make sum 0 (by choosing no elements)

    # Iterate over each number in the array
    for num in arr:
        # Update the dp array from back to front
        for j in range(S, num - 1, -1):
            dp[j] = (dp[j] + dp[j - num]) % MOD

    return dp[S]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    S = int(data[1])
    arr = list(map(int, data[2:n+2]))
    
    result = count_subsets_with_sum(n, S, arr)
    print(result)
```

### Explanation of the Code:

1. **Function Definition**: The function `count_subsets_with_sum` takes three parameters: the number of elements `n`, the target sum `S`, and the list of integers `arr`.

2. **Dynamic Programming Array**: We create a list `dp` of size `S + 1` initialized to zero, where `dp[j]` will hold the number of ways to achieve the sum `j` using the elements seen so far. We set `dp[0]` to 1 because there is one way to achieve the sum of 0 (by choosing no elements).

3. **Filling the DP Array**: For each number in the input array, we update the `dp` array from back to front. This is crucial to ensure that each number is only used once per subset.

4. **Result**: After processing all numbers, `dp[S]` will contain the number of subsets that sum to `S`. We return this value modulo \(10^9 + 7\).

5. **Input Handling**: The program reads input from standard input, splits it into manageable parts, and converts the necessary parts into integers.

6. **Output**: Finally, the result is printed.

### Example Usage:
If you run the program with the input:
```
4 5
1 2 3 4
```
It will output:
```
2
```
This indicates that there are 2 subsets of the given integers that sum to exactly 5.