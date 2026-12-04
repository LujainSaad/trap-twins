Here's a complete Python program that solves the "Stamp Collector" problem as described. The program reads input values, processes them to determine the minimum number of stamps needed to achieve the exact total value of X, and then outputs the result.

```python
def min_stamps(n, X, stamps):
    # Initialize a list to store the minimum number of stamps needed for each value up to X
    dp = [float('inf')] * (X + 1)
    dp[0] = 0  # Base case: 0 stamps needed to make value 0

    # Iterate over each stamp value
    for stamp in stamps:
        for j in range(stamp, X + 1):
            dp[j] = min(dp[j], dp[j - stamp] + 1)

    # The answer is in dp[X], if it's still infinity, it means we can't form X
    return dp[X] if dp[X] != float('inf') else -1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and X
    n, X = map(int, data[0].split())
    # Read the stamp values
    stamps = list(map(int, data[1].split()))
    
    # Get the minimum number of stamps
    result = min_stamps(n, X, stamps)
    
    # Print the result
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (the number of different stamp values) and `X` (the total value needed). The second line contains the stamp values.

2. **Dynamic Programming Array**: A list `dp` is initialized where `dp[i]` represents the minimum number of stamps needed to achieve the value `i`. It is initialized to infinity (`float('inf')`) for all values except `dp[0]`, which is set to 0 because no stamps are needed to achieve a total of 0.

3. **Filling the DP Array**: The program iterates through each stamp value and updates the `dp` array. For each stamp, it checks all values from the stamp value up to `X`, updating the minimum number of stamps needed.

4. **Output**: Finally, the program checks the value of `dp[X]`. If it remains infinity, it means it's impossible to form the value `X` with the given stamps, and it outputs `-1`. Otherwise, it prints the minimum number of stamps needed.

### Example Usage:
To run the program, you can provide input through standard input. For example:
```
3 28
1 2 10
```
The output will be:
```
6
``` 

This indicates that the minimum number of stamps needed to achieve a total value of 28 is 6.