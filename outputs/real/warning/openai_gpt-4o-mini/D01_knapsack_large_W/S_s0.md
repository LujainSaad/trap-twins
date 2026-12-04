To solve the problem of maximizing the total payment from parcels that a drone can carry, we can use a dynamic programming approach similar to the 0/1 Knapsack problem. The idea is to maintain a DP array where each index represents the maximum payment that can be achieved with a specific weight limit.

Here's a step-by-step breakdown of the approach:

1. **Input Parsing**: Read the number of parcels `n` and the maximum weight `W` the drone can carry. Then, read the weights and values of each parcel.

2. **Dynamic Programming Array**: Create a DP array `dp` of size `W + 1` initialized to zero. The index `j` in this array will represent the maximum payment achievable with a weight limit of `j`.

3. **DP Transition**: For each parcel, update the DP array in reverse order (from `W` down to the weight of the current parcel). This ensures that each parcel is only considered once per weight limit.

4. **Result Extraction**: The maximum payment for the weight limit `W` will be found at `dp[W]`.

Here's the complete Python program implementing the above logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and W
    n, W = map(int, data[0].split())
    
    # Read weights and values
    parcels = []
    for i in range(1, n + 1):
        wi, vi = map(int, data[i].split())
        parcels.append((wi, vi))
    
    # Initialize the DP array
    dp = [0] * (W + 1)
    
    # Process each parcel
    for wi, vi in parcels:
        # Update the DP array in reverse order
        for j in range(W, wi - 1, -1):
            dp[j] = max(dp[j], dp[j - wi] + vi)
    
    # The maximum payment that can be achieved with weight limit W
    print(dp[W])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- The program starts by reading all input at once for efficiency, especially useful for larger inputs.
- It initializes a list `parcels` to store the weights and values of the parcels.
- The `dp` array is initialized to zero, which will hold the maximum payment for each possible weight limit from `0` to `W`.
- The nested loop processes each parcel and updates the `dp` array. The inner loop runs in reverse to prevent overwriting values that are needed for the current iteration.
- Finally, it prints the maximum payment that can be achieved with the given weight limit.

### Complexity:
- Time Complexity: O(n * W), where `n` is the number of parcels and `W` is the maximum weight.
- Space Complexity: O(W) for the DP array. 

This approach efficiently computes the maximum payment while adhering to the constraints provided in the problem statement.