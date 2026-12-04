To solve this problem, we need to maximize the total value of items selected for a knapsack without exceeding its weight capacity. Given the constraints where the maximum weight capacity \( W \) can be as large as \( 10^9 \) and the number of items \( n \) is up to 100, a traditional dynamic programming approach based on weight would be infeasible due to high memory and time complexity. Instead, we use a dynamic programming approach based on the total value of the items.

### Approach
1. **Problem Analysis**: The problem is a classic 0/1 knapsack problem where each item can be taken at most once. The challenge lies in efficiently handling large \( W \) (up to \( 10^9 \)) while leveraging the fact that the total value of items is manageable (up to \( 100 \times 1000 = 100,000 \)).

2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the minimum weight required to achieve a total value of \( j \). Initialize `dp[0]` to 0 (indicating zero value requires zero weight) and all other entries to a large number (indicating initially unreachable states).

3. **Processing Items**: For each item, update the `dp` array in reverse order (from the highest possible value down to the item's value). This ensures each item is only considered once. For each value \( j \), if including the current item results in a lower weight to achieve \( j \), update `dp[j]`.

4. **Finding the Result**: After processing all items, traverse the `dp` array from the highest possible value downwards. The first value \( j \) where `dp[j]` is within the weight capacity \( W \) is the maximum achievable value.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    W = int(data[1])
    items = []
    total_value = 0
    index = 2
    for i in range(n):
        w_i = int(data[index])
        v_i = int(data[index+1])
        index += 2
        items.append((w_i, v_i))
        total_value += v_i
        
    dp = [10**18] * (total_value + 1)
    dp[0] = 0
    
    for w, v in items:
        for j in range(total_value, v - 1, -1):
            if dp[j - v] + w < dp[j]:
                dp[j] = dp[j - v] + w
                
    ans = 0
    for j in range(total_value, -1, -1):
        if dp[j] <= W:
            ans = j
            break
            
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of items) and \( W \) (knapsack capacity). Subsequent lines provide each item's weight and value.
2. **Initialization**: The `dp` array is initialized to store the minimum weight required for each possible total value. The size of `dp` is \( \text{total\_value} + 1 \), where `total_value` is the sum of all item values.
3. **Processing Items**: For each item, the `dp` array is updated in reverse order (from `total_value` down to the item's value) to ensure each item is only considered once. This update checks if including the current item reduces the weight needed to achieve a given value.
4. **Result Extraction**: The solution is found by traversing the `dp` array from the highest value downwards. The first value \( j \) where `dp[j]` is less than or equal to \( W \) is the answer, as it represents the highest achievable value within the weight constraint.

This approach efficiently handles the large \( W \) constraint by focusing on the manageable total value of items, leveraging dynamic programming to minimize the weight for each achievable value. The complexity is \( O(n \times \text{total\_value}) \), which is feasible given the constraints.