
To solve this problem, we need to maximize the total payment a drone can receive by selecting a subset of parcels it can carry without exceeding its weight capacity. This is a classic 0-1 knapsack problem where each parcel can either be included or excluded from the set.

### Approach
1. **Problem Analysis**: The drone has a maximum weight capacity \( W \). Each parcel \( i \) has a weight \( w_i \) and a value \( v_i \). The goal is to select parcels such that their total weight is at most \( W \) and their total value is maximized.
2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the maximum value achievable with a weight capacity of \( j \).
3. **Initialization**: Initialize `dp` with zeros, indicating that initially, with zero capacity, the maximum value is zero.
4. **Processing Parcels**: For each parcel, update the `dp` array in reverse order (from \( W \) down to the parcel's weight). This ensures each parcel is only considered once (0-1 knapsack).
5. **State Update**: For each weight capacity \( j \) from \( W \) down to the current parcel's weight \( w_i \), check if including the parcel increases the value for \( j \). If so, update `dp[j]` to `dp[j - w_i] + v_i`.
6. **Result Extraction**: After processing all parcels, the maximum value in the `dp` array gives the solution.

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
        v = int(data[index + 1])
        index += 2
        items.append((w, v))
    
    dp = [0] * (W + 1)
    
    for w, v in items:
        for j in range(W, w - 1, -1):
            new_val = dp[j - w] + v
            if new_val > dp[j]:
                dp[j] = new_val
                
    print(max(dp))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of parcels) and \( W \) (weight capacity). The subsequent lines contain the weight and value for each parcel.
2. **Initialization**: The `dp` array is initialized to store the maximum value achievable for each possible weight capacity up to \( W \).
3. **Processing Each Parcel**: For each parcel, the algorithm checks all possible weights from \( W \) down to the parcel's weight. This reverse iteration ensures that each parcel is only considered once in the knapsack.
4. **Updating State**: For each weight \( j \), if including the current parcel (weighing \( w_i \)) increases the value achievable at \( j \) (i.e., `dp[j - w_i] + v_i > dp[j]`), the state is updated.
5. **Result**: The maximum value in the `dp` array after processing all parcels is printed, representing the highest payment the drone can achieve without exceeding its weight capacity.

This approach efficiently solves the problem using dynamic programming with a time complexity of \( O(n \times W) \), which is feasible given the constraints \( n \leq 100 \) and \( W \leq 10^5 \). The space complexity is \( O(W) \), optimized by using a 1D array for dynamic programming.