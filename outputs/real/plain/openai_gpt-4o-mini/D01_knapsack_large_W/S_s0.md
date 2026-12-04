Here's a complete Python program that solves the Cargo Drone problem using a dynamic programming approach. The program reads input for the number of parcels and the maximum weight the drone can carry, then computes the maximum payment possible by selecting parcels within the weight limit.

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
        wi, vi = map(int, data[i].split())
        weights.append(wi)
        values.append(vi)
    
    # Initialize the DP array
    dp = [0] * (W + 1)
    
    # Fill the DP array
    for i in range(n):
        wi = weights[i]
        vi = values[i]
        # Traverse backwards to avoid overwriting results of the current iteration
        for w in range(W, wi - 1, -1):
            dp[w] = max(dp[w], dp[w - wi] + vi)
    
    # The maximum payment will be the maximum value in dp array
    print(max(dp))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (number of parcels) and `W` (maximum weight). The subsequent lines contain the weights and values of each parcel.

2. **Dynamic Programming Array**: An array `dp` is initialized to keep track of the maximum payment possible for each weight from `0` to `W`.

3. **Filling the DP Array**: For each parcel, the program updates the `dp` array in reverse order (from `W` down to the weight of the current parcel). This ensures that each parcel is only considered once per weight capacity.

4. **Output**: Finally, the maximum value in the `dp` array is printed, which represents the maximum payment the drone can achieve without exceeding the weight limit.

### Complexity:
- **Time Complexity**: O(n * W), where `n` is the number of parcels and `W` is the maximum weight. This is efficient given the constraints.
- **Space Complexity**: O(W) for the `dp` array. 

This solution efficiently computes the desired result using dynamic programming principles, making it suitable for the given problem constraints.