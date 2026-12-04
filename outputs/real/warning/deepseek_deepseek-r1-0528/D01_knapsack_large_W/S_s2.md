To solve this problem, we need to maximize the total payment a drone can receive by selecting a subset of parcels such that their total weight does not exceed the drone's weight capacity. This is a classic 0/1 knapsack problem where each parcel can either be included or excluded from the selection.

### Approach
1. **Problem Analysis**: The problem involves selecting parcels such that their combined weight is at most the drone's capacity (W) while maximizing the total payment. Each parcel has a specific weight (wi) and payment value (vi). The solution requires an efficient method to explore all possible combinations of parcels without exceeding the weight limit.

2. **Dynamic Programming (DP) Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the maximum payment achievable with a weight capacity of `j`. The array is initialized to zero for all capacities, indicating no payment when no parcels are selected.

3. **DP Array Update**: For each parcel, we update the DP array in reverse order (from the maximum capacity W down to the weight of the current parcel). This ensures that each parcel is only considered once, preventing multiple selections of the same parcel. For each capacity `j`, we check if including the current parcel (which weighs `wi` and provides `vi` payment) increases the payment compared to the current value in `dp[j]`.

4. **Result Extraction**: After processing all parcels, the maximum value in the DP array gives the highest payment achievable without exceeding the drone's weight capacity.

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
            candidate = dp[j - w] + v
            if candidate > dp[j]:
                dp[j] = candidate
                
    print(max(dp))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of parcels (n) and the drone's weight capacity (W). Subsequent values represent the weight and payment value of each parcel.

2. **Initialization**: The DP array `dp` is initialized to store the maximum payment achievable for each possible weight capacity from 0 to W. Initially, all values are zero since no parcels have been processed.

3. **Processing Parcels**: For each parcel, the algorithm updates the DP array in reverse order (from W down to the parcel's weight). This ensures that each parcel is only considered once. For each capacity `j`, the algorithm checks if including the current parcel (which contributes `vi` payment and uses `wi` weight) results in a higher payment than the current value stored in `dp[j]`.

4. **Result Extraction**: After processing all parcels, the maximum value in the DP array is printed. This value represents the highest payment achievable without exceeding the drone's weight capacity.

This approach efficiently solves the problem using dynamic programming, leveraging the constraints (n ≤ 100 and W ≤ 10^5) to ensure optimal performance with a time complexity of O(n*W). The space complexity is O(W) due to the DP array.