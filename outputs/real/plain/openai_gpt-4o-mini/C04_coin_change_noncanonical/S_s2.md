Here's a complete Python program that solves the "Stamp Collector" problem as described. The program reads input values, processes them to find the minimum number of stamps needed to achieve the exact total value of X, and then outputs the result.

```python
def min_stamps(n, X, stamps):
    # Initialize a list to store the minimum number of stamps needed for each value up to X
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 stamps needed to make value 0

    # Iterate through each stamp value
    for stamp in stamps:
        for value in range(stamp, X + 1):
            dp[value] = min(dp[value], dp[value - stamp] + 1)

    return dp[X]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and X
    n, X = map(int, data[0].split())
    # Read the stamp values
    stamps = list(map(int, data[1].split()))
    
    # Get the minimum number of stamps needed
    result = min_stamps(n, X, stamps)
    
    # If result is still infinity, it means it's not possible to form X
    print(result if result != float('inf') else -1)
```

### Explanation of the Code:

1. **Function Definition**: The function `min_stamps(n, X, stamps)` computes the minimum number of stamps needed to achieve the total value of X using dynamic programming.

2. **Dynamic Programming Array**: We create an array `dp` where `dp[i]` represents the minimum number of stamps needed to achieve the value `i`. We initialize `dp[0]` to 0 (since no stamps are needed to achieve a value of 0) and all other values to infinity (`float('inf')`).

3. **Filling the DP Array**: We iterate through each stamp value and for each value from the stamp value to X, we update the `dp` array to reflect the minimum number of stamps needed.

4. **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming environments.

5. **Output**: Finally, we check if `dp[X]` is still infinity, which would indicate that it's impossible to form the value X with the given stamps. If it's possible, we print the result; otherwise, we print `-1`.

### Example Usage:
To use this program, you would typically run it in an environment where you can provide input through standard input, such as a terminal or an online judge system. The program will read the input, process it, and print the minimum number of stamps required.