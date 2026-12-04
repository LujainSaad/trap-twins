Here's a complete Python program that solves the "Stamp Collector" problem as described. The program reads from standard input, processes the input to determine the minimum number of stamps needed to achieve a total value of X, and then outputs the result.

```python
def min_stamps(n, X, stamps):
    # Initialize a list to store the minimum number of stamps needed for each value up to X
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 stamps are needed to make the value 0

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
    
    # Print the result
    print(result)
```

### Explanation of the Code:
1. **Function Definition**: The `min_stamps` function takes the number of stamp types `n`, the target value `X`, and a list of stamp values.
2. **Dynamic Programming Array**: We create a list `dp` where `dp[i]` represents the minimum number of stamps needed to achieve the value `i`. It is initialized to infinity (`float('inf')`) for all values except `dp[0]`, which is set to 0 (since no stamps are needed to make the value 0).
3. **Filling the DP Array**: For each stamp value, we iterate through all possible values from that stamp value up to `X`. We update the `dp` array to reflect the minimum number of stamps needed to achieve each value.
4. **Input Handling**: The program reads input from standard input, splits it into lines, and processes the first line for `n` and `X`, and the second line for the stamp values.
5. **Output**: Finally, the program prints the minimum number of stamps needed to achieve the value `X`.

### Example Usage:
To run the program, you would typically provide input in the specified format. For example:
```
3 28
1 2 10
```
The output for this input would be `6`, indicating that the minimum number of stamps needed to make a total of 28 is 6.