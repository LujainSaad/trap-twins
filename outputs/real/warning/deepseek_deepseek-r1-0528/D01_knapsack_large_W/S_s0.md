
To solve this problem, we need to maximize the total payment a drone can receive by selecting a subset of parcels such that their total weight does not exceed the drone's weight capacity. This is a classic 0-1 knapsack problem, where each item can be either included or excluded from the knapsack.

### Approach
1. **Problem Analysis**: The problem involves selecting a subset of parcels (each with a specific weight and value) such that the total weight of the selected parcels is at most the drone's capacity (W), and the total value (payment) is maximized. The constraints are that the number of parcels (n) is up to 100 and the maximum weight (W) is up to 100,000.

2. **Dynamic Programming Setup**: We use a dynamic programming (DP) approach where `dp[j]` represents the maximum value achievable with a total weight of exactly `j`. The array `dp` is initialized to negative infinity for all weights except `dp[0]` (which is 0, representing the base case of zero weight and zero value).

3. **DP Array Update**: For each parcel, we update the DP array in reverse order (from W down to the parcel's weight). This ensures that each parcel is only considered once (0-1 knapsack). For each weight `j`, if including the current parcel (with weight `w_i` and value `v_i`) results in a higher value than the current `dp[j]`, we update `dp[j]` to `dp[j - w_i] + v_i`.

4. **Result Extraction**: After processing all parcels, the solution is the maximum value in the DP array, which corresponds to the maximum payment achievable within the weight constraint.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    W = int(data[1])
    items = []
    index = 2
    for i in range(n):
        w = int(data[index])
        v = int(data[index+1])
        index += 2
        items.append((w, v))
    
    dp = [-10**18] * (W + 1)
    dp[0] = 0
    
    for w, v in items:
        for j in range(W, w - 1, -1):
            if dp[j] < dp[j - w] + v:
                dp[j] = dp[j - w] + v
                
    print(max(dp))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of parcels (n) and the drone's weight capacity (W). The subsequent lines contain the weight and value of each parcel.
2. **Initialization**: The DP array `dp` is initialized to negative infinity for all indices except `dp[0]`, which is set to 0. This setup ensures that only achievable weights (starting from 0) are considered during updates.
3. **Processing Parcels**: For each parcel, the DP array is updated in reverse order (from W down to the parcel's weight). This reverse iteration prevents the same parcel from being used multiple times (a key aspect of the 0-1 knapsack problem).
4. **Updating DP Values**: For each weight `j`, if including the current parcel (thus adding its weight `w` and value `v`) results in a higher value than the current `dp[j]`, the value is updated.
5. **Result Calculation**: The maximum value in the DP array after processing all parcels is printed, representing the highest payment achievable without exceeding the drone's weight capacity.

This approach efficiently solves the problem using dynamic programming, leveraging the constraints to ensure optimal performance even for the upper limits of the input sizes.