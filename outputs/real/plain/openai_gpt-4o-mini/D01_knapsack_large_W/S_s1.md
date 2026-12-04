Here's a complete Python program that solves the Cargo Drone problem using a dynamic programming approach, which is suitable for the 0/1 Knapsack problem. The program reads input, processes the data, and outputs the maximum total payment that can be achieved by selecting parcels within the weight limit.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and W
    n, W = map(int, data[0].split())
    
    # Initialize lists for weights and values
    weights = []
    values = []
    
    # Read each parcel's weight and value
    for i in range(1, n + 1):
        wi, vi = map(int, data[i].split())
        weights.append(wi)
        values.append(vi)
    
    # Create a DP array to store the maximum value for each weight
    dp = [0] * (W + 1)
    
    # Process each parcel
    for i in range(n):
        wi = weights[i]
        vi = values[i]
        
        # Update the DP array in reverse order
        for w in range(W, wi - 1, -1):
            dp[w] = max(dp[w], dp[w - wi] + vi)
    
    # The maximum payment is the maximum value we can achieve with weight limit W
    print(dp[W])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of parcels `n` and the maximum weight `W`. The subsequent lines contain the weights and values of each parcel.

2. **Dynamic Programming Array**: An array `dp` of size `W + 1` is initialized to store the maximum payment possible for each weight from `0` to `W`.

3. **Filling the DP Array**: For each parcel, the program updates the `dp` array in reverse order. This ensures that each parcel is only considered once (0/1 Knapsack). The maximum value for each weight is calculated by either including the current parcel or excluding it.

4. **Output**: Finally, the maximum payment that can be achieved with the weight limit `W` is printed.

### Complexity:
- **Time Complexity**: O(n * W), where `n` is the number of parcels and `W` is the maximum weight.
- **Space Complexity**: O(W) for the DP array.

This solution efficiently handles the constraints provided in the problem statement.