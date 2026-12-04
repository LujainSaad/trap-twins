To solve the problem of finding the minimum number of stamps needed to achieve a total value of X using stamps of given values, we can utilize a dynamic programming approach. The problem can be likened to the "coin change problem," where we want to minimize the number of coins (or stamps, in this case) needed to reach a certain amount.

Here's a step-by-step breakdown of the approach:

1. **Input Parsing**: Read the number of stamp values `n`, the target value `X`, and the list of stamp values.

2. **Dynamic Programming Table Initialization**: Create a list `dp` where `dp[i]` will store the minimum number of stamps needed to achieve the value `i`. Initialize `dp[0]` to `0` (since no stamps are needed to achieve a total of `0`) and all other entries to infinity (or a large number) to signify that those values are initially unreachable.

3. **Filling the DP Table**: For each stamp value, iterate through possible totals from the stamp value up to `X`. For each total, update the `dp` table to reflect the minimum number of stamps needed to achieve that total by considering the current stamp.

4. **Output the Result**: After filling the DP table, the value at `dp[X]` will give the minimum number of stamps needed to achieve the total `X`. If `dp[X]` remains infinity, it means it's not possible to achieve that total with the given stamps.

Here's the complete Python program implementing this approach:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, X = map(int, data[0].split())
    stamps = list(map(int, data[1].split()))
    
    # Initialize the dp array with a large number (infinity)
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 stamps needed to make value 0
    
    # Fill the dp array
    for stamp in stamps:
        for value in range(stamp, X + 1):
            dp[value] = min(dp[value], dp[value - stamp] + 1)
    
    # The answer is in dp[X]
    print(dp[X] if dp[X] != float('inf') else -1)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and parse the number of stamp types and the target value.
- We initialize a dynamic programming list `dp` with a size of `X + 1`, where each entry is set to infinity except for `dp[0]`, which is set to `0`.
- We iterate through each stamp value and update the `dp` list for all possible totals that can be formed using that stamp.
- Finally, we check the value of `dp[X]`. If it is still infinity, it means we cannot form the total `X` with the given stamps, and we print `-1`. Otherwise, we print the minimum number of stamps needed.

This solution efficiently computes the result with a time complexity of O(n * X), which is feasible given the constraints.