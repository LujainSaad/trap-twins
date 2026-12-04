Here's a complete Python 3 program that solves the 0/1 Knapsack problem as described in your prompt. The program uses dynamic programming to find the maximum total value that can be achieved without exceeding the weight limit.

```python
def knapsack(n, W, items):
    # Create a DP array to store the maximum value at each weight
    dp = [0] * (W + 1)
    
    # Iterate through each item
    for weight, value in items:
        # Traverse the dp array backwards
        for w in range(W, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)
    
    # The maximum value will be at dp[W]
    return dp[W]

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and W
    n, W = map(int, data[0].split())
    
    # Read the items
    items = []
    for i in range(1, n + 1):
        wi, vi = map(int, data[i].split())
        items.append((wi, vi))
    
    # Calculate the maximum value
    max_value = knapsack(n, W, items)
    
    # Print the result
    print(max_value)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Function `knapsack(n, W, items)`**:
   - This function implements the dynamic programming approach to solve the knapsack problem.
   - It initializes a list `dp` where `dp[w]` will hold the maximum value that can be achieved with a total weight `w`.
   - It iterates over each item and updates the `dp` list in reverse order to ensure that each item is only considered once.

2. **Function `main()`**:
   - Reads input from standard input.
   - Parses the number of items `n` and the maximum weight `W`.
   - Collects the items' weights and values into a list.
   - Calls the `knapsack` function to compute the maximum value and prints the result.

### How to Run the Program:
- You can run this program in an environment that supports Python 3.
- Provide the input in the specified format either through standard input or by redirecting from a file.

### Example Usage:
For the input:
```
3 8
3 30
4 50
5 60
```
The output will be:
```
90
``` 

This indicates that the maximum value that can be achieved with the given items and weight limit is 90.