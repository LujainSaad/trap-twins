To solve the Cargo Drone problem, we can use a dynamic programming approach similar to the classic 0/1 Knapsack problem. The idea is to maintain a DP array where each index represents the maximum value that can be achieved with a certain weight capacity.

Here's a complete Python program that implements this solution:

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
    
    # Read weights and values
    for i in range(1, n + 1):
        w, v = map(int, data[i].split())
        weights.append(w)
        values.append(v)
    
    # Initialize the DP array
    dp = [0] * (W + 1)
    
    # Process each parcel
    for i in range(n):
        w = weights[i]
        v = values[i]
        # Update the DP array in reverse order
        for j in range(W, w - 1, -1):
            dp[j] = max(dp[j], dp[j - w] + v)
    
    # The maximum payment is the maximum value we can achieve with weight W
    print(dp[W])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains the number of parcels `n` and the maximum weight `W`. The subsequent lines contain the weights and values of each parcel.

2. **Dynamic Programming Array**: We create a list `dp` of size `W + 1` initialized to zero. This list will store the maximum payment that can be achieved for each possible weight from `0` to `W`.

3. **Filling the DP Array**: For each parcel, we iterate through the possible weights in reverse order (from `W` down to the weight of the current parcel). This ensures that we do not use the same parcel more than once. For each weight `j`, we update `dp[j]` to be the maximum of its current value or the value obtained by including the current parcel.

4. **Output**: Finally, we print the maximum payment that can be achieved with the full weight capacity `W`, which is stored in `dp[W]`.

### Complexity:
- **Time Complexity**: O(n * W), where `n` is the number of parcels and `W` is the maximum weight.
- **Space Complexity**: O(W), for the DP array.

This approach efficiently computes the maximum payment the drone can achieve while adhering to the weight limit.