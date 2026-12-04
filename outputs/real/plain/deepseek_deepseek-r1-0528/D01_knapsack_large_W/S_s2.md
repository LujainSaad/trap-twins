
To solve this problem, we need to maximize the total payment a drone can receive by selecting a subset of parcels such that their total weight does not exceed the drone's weight capacity. This is a classic 0-1 knapsack problem where each parcel can be either included or excluded from the selection.

### Approach
1. **Problem Analysis**: The problem involves selecting parcels such that their combined weight is at most the drone's capacity (W) while maximizing the total payment. Each parcel can be chosen at most once.
2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the maximum payment achievable with a weight capacity of `j`.
3. **Initialization**: Initialize the `dp` array with zeros, indicating no payment can be made with zero capacity initially.
4. **Processing Parcels**: For each parcel, update the `dp` array from the highest capacity down to the weight of the current parcel. This ensures each parcel is only considered once.
5. **Update Rule**: For each capacity `j` from `W` down to the parcel's weight `w_i`, update `dp[j]` to be the maximum of its current value or the value obtained by including the current parcel (i.e., `dp[j - w_i] + v_i`).
6. **Result Extraction**: After processing all parcels, the maximum value in the `dp` array gives the solution, as it represents the highest payment achievable within the weight constraint.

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
        w_i = int(data[index])
        v_i = int(data[index + 1])
        index += 2
        items.append((w_i, v_i))
    
    dp = [0] * (W + 1)
    
    for w_i, v_i in items:
        for j in range(W, w_i - 1, -1):
            if dp[j - w_i] + v_i > dp[j]:
                dp[j] = dp[j - w_i] + v_i
                
    print(max(dp))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of parcels) and `W` (maximum weight the drone can carry).
2. **Storing Parcels**: Each subsequent line contains the weight and value of a parcel, stored as tuples in a list.
3. **Dynamic Programming Array**: The `dp` array is initialized to store the maximum value achievable for each possible weight capacity up to `W`.
4. **Processing Each Parcel**: For each parcel, the algorithm updates the `dp` array from `W` down to the parcel's weight. This backward iteration ensures that each parcel is only considered once in the computation.
5. **Updating Values**: For each capacity `j`, if including the current parcel (weighing `w_i` and valued `v_i`) results in a higher payment than the current `dp[j]`, the value is updated.
6. **Result**: The maximum value in the `dp` array after processing all parcels is printed, representing the optimal solution.

This approach efficiently solves the problem using dynamic programming with a time complexity of O(n*W), which is feasible given the constraints (n ≤ 100 and W ≤ 10^5). The space complexity is O(W) due to the `dp` array.