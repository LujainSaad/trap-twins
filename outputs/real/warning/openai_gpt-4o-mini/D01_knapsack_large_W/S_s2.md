To solve the problem of maximizing the total payment from parcels that a drone can carry, we can utilize a dynamic programming approach similar to the classic "0/1 Knapsack Problem". The idea is to maintain a DP array where each index represents the maximum payment that can be achieved with a specific weight limit.

Here's a step-by-step breakdown of the approach:

1. **Input Parsing**: Read the number of parcels `n` and the maximum weight `W` the drone can carry. Then, read the weights and values of each parcel.

2. **Dynamic Programming Array Initialization**: Create a DP array `dp` of size `W + 1` initialized to zero. This array will store the maximum payment that can be achieved for each possible weight from `0` to `W`.

3. **DP Array Update**: For each parcel, update the DP array in reverse order (from `W` down to the weight of the current parcel). This ensures that each parcel is only considered once for each weight limit.

4. **Result Extraction**: The maximum payment that can be achieved with the weight limit `W` will be found at `dp[W]`.

Here is the complete Python program implementing the above logic:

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
        for w in range(W, wi - 1, -1):
            dp[w] = max(dp[w], dp[w - wi] + vi)
    
    # The answer is the maximum payment we can achieve with weight limit W
    print(dp[W])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially since the input size can be large.
- We parse the first line to get `n` (number of parcels) and `W` (maximum weight).
- We then read the weights and values of each parcel into a list called `parcels`.
- The DP array `dp` is initialized to zero, where `dp[w]` will eventually hold the maximum payment for weight `w`.
- For each parcel, we iterate backwards through the DP array to ensure that we do not reuse the same parcel multiple times in the same iteration.
- Finally, we print the maximum payment that can be achieved with the weight limit `W`, which is stored in `dp[W]`.

This solution efficiently computes the maximum payment while adhering to the constraints provided in the problem statement.