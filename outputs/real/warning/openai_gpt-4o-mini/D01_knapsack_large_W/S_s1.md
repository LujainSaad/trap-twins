To solve the problem of maximizing the total payment from parcels that a drone can carry, we can utilize a dynamic programming approach similar to the 0/1 Knapsack problem. Here's a step-by-step breakdown of the solution:

1. **Understanding the Problem**: We have `n` parcels, each with a weight `wi` and a value `vi`. The drone can carry a maximum weight of `W`. Our goal is to select parcels such that their total weight does not exceed `W` and their total value is maximized.

2. **Dynamic Programming Table**: We'll create a DP array where `dp[j]` represents the maximum value that can be achieved with a weight limit of `j`. The size of this array will be `W + 1` to accommodate all weight limits from `0` to `W`.

3. **Filling the DP Table**: For each parcel, we will iterate through the possible weights in reverse (from `W` down to the weight of the current parcel). This ensures that we do not use the same parcel more than once.

4. **Final Result**: The maximum value that can be achieved with the weight limit `W` will be found in `dp[W]`.

Here is the complete Python program implementing this approach:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and W
    n, W = map(int, data[0].split())
    
    # Initialize the parcels list
    parcels = []
    
    # Read the parcels' weights and values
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
    
    # The maximum payment we can achieve with weight limit W
    print(dp[W])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input directly from standard input and parse the number of parcels `n` and the maximum weight `W`.
- We store the weights and values of the parcels in a list called `parcels`.
- We initialize a DP array `dp` of size `W + 1` to zero.
- For each parcel, we update the DP array from the back to the front to ensure that each parcel is only considered once.
- Finally, we print the maximum value that can be achieved with the given weight limit `W`, which is stored in `dp[W]`.

### Complexity:
- **Time Complexity**: O(n * W), where `n` is the number of parcels and `W` is the maximum weight.
- **Space Complexity**: O(W) for the DP array. 

This solution efficiently computes the maximum payment the drone can achieve while adhering to the weight constraints.