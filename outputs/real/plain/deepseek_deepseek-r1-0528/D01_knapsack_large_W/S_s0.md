To solve this problem, we need to select a set of parcels such that their total weight does not exceed the drone's maximum lifting capacity (W grams) while maximizing the total payment. This is a classic 0-1 knapsack problem where each parcel can be either included or excluded from the set.

### Approach
1. **Problem Analysis**: The problem involves selecting a subset of items (parcels) such that their total weight is at most W, and their total value (payment) is maximized. Given the constraints (n ≤ 100 and W ≤ 10^5), a dynamic programming approach is feasible.
2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the maximum value achievable with a capacity of `j` grams. The array is initialized to zero for all capacities.
3. **Iterative Update**: For each parcel, we update the `dp` array in reverse order (from W down to the parcel's weight). This ensures that each parcel is only considered once (0-1 knapsack). For each capacity `j`, we check if including the current parcel (weighing `w` grams and valued at `v` coins) improves the value `dp[j]`.
4. **Tracking Maximum Value**: During the update process, we keep track of the maximum value encountered in the `dp` array to avoid a final pass through the array, optimizing the solution slightly.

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
    ans = 0
    
    for w, v in items:
        for j in range(W, w - 1, -1):
            candidate = dp[j - w] + v
            if candidate > dp[j]:
                dp[j] = candidate
                if candidate > ans:
                    ans = candidate
                    
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains `n` (number of parcels) and `W` (maximum weight the drone can lift). Subsequent lines contain the weight and value of each parcel.
2. **Initialization**: The `dp` array is initialized to store the maximum value achievable for each possible weight capacity (from 0 to W). Initially, all values are zero since no parcels have been considered.
3. **Processing Parcels**: For each parcel, the algorithm updates the `dp` array in reverse order (from W down to the parcel's weight). This ensures that each parcel is only used once in the knapsack.
4. **Updating Values**: For each capacity `j`, the algorithm checks if including the current parcel (which weighs `w` and adds value `v`) would improve the value stored in `dp[j]`. If so, it updates `dp[j]` and checks if this new value is the highest encountered so far, updating `ans` if necessary.
5. **Output Result**: After processing all parcels, the maximum value (`ans`) is printed, representing the highest total payment achievable without exceeding the drone's weight capacity.

This approach efficiently solves the knapsack problem within the given constraints, leveraging dynamic programming to explore all possible subsets of parcels while optimizing both time and space complexity.