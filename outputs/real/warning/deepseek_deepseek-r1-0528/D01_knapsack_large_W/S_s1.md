To solve this problem, we need to maximize the total payment from delivering parcels using a drone that can lift at most a certain weight. The problem is a classic 0-1 knapsack problem where each parcel can be either included or excluded from the drone's cargo. The goal is to select a subset of parcels such that their total weight does not exceed the drone's weight capacity, and their total payment is maximized.

### Approach
1. **Problem Analysis**: The problem involves selecting a subset of parcels (each with a specific weight and value) such that the sum of their weights is at most the drone's capacity (W), and the sum of their values is maximized. This is a standard knapsack problem.
2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the maximum value achievable with a total weight of exactly `j`.
3. **Initialization**: Initialize the `dp` array with zeros, indicating that initially, with zero weight, the value is zero.
4. **Processing Parcels**: For each parcel, iterate backwards through the `dp` array from the drone's maximum capacity (W) down to the weight of the current parcel. This backward iteration ensures that each parcel is only considered once (0-1 knapsack).
5. **Updating DP Array**: For each weight `j` in the range from W down to the current parcel's weight, update `dp[j]` if including the current parcel (thus adding its value to `dp[j - weight]`) results in a higher value than the current `dp[j]`.
6. **Result Extraction**: After processing all parcels, the maximum value in the `dp` array gives the solution, as it represents the highest value achievable with any weight up to W.

### Solution Code
```python
def main():
    import sys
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
    
    dp = [0] * (W + 1)
    
    for w, v in items:
        for j in range(W, w - 1, -1):
            candidate = dp[j - w] + v
            if candidate > dp[j]:
                dp[j] = candidate
                
    print(max(dp))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of parcels `n` and the drone's weight capacity `W`. The subsequent lines contain the weight and value of each parcel.
2. **Initialization**: The `dp` array is initialized to store the maximum value achievable for each possible weight from 0 to W. Initially, all values are zero because no parcels have been processed yet.
3. **Processing Parcels**: For each parcel, the algorithm processes the `dp` array from the highest weight (W) down to the weight of the current parcel. This backward processing ensures that each parcel is only considered once in the knapsack.
4. **Updating Values**: For each weight `j`, the algorithm checks if including the current parcel (which weighs `w` and provides value `v`) would increase the value stored in `dp[j]`. If so, `dp[j]` is updated to `dp[j - w] + v`.
5. **Result Extraction**: After processing all parcels, the maximum value in the `dp` array is printed. This value represents the highest payment achievable without exceeding the drone's weight capacity.

This approach efficiently solves the problem using dynamic programming, leveraging the constraints to ensure optimal performance. The backward iteration through the `dp` array ensures that each parcel is only used once, adhering to the 0-1 knapsack problem requirements.