
To solve this problem, we need to find the maximum total value of items that can be placed in a backpack without exceeding its weight capacity. Each item can be taken at most once. Given the constraints where the weight capacity \( W \) can be as large as \( 10^9 \) and the number of items \( n \) is up to 100, a traditional dynamic programming approach based on weight is infeasible. Instead, we use a dynamic programming approach based on the total value of the items.

### Approach
1. **Problem Analysis**: The problem is a classic 0/1 Knapsack problem. The challenge lies in the large value of \( W \) (up to \( 10^9 \)), which makes a weight-based DP approach impractical. However, the values of the items are relatively small (each \( v_i \leq 1000 \)), so the maximum possible total value is \( 100 \times 1000 = 100,000 \).

2. **Dynamic Programming Setup**: We use a DP array where `dp[j]` represents the minimum weight required to achieve a total value \( j \). Initialize `dp[0]` to 0 (since zero value requires zero weight) and all other entries to a large number (infinity).

3. **Processing Items**: For each item, update the DP array in reverse order (from the maximum possible value down to the item's value). This ensures each item is only considered once. For each value \( j \), if including the current item results in a lower weight to achieve \( j \), update `dp[j]`.

4. **Finding the Result**: After processing all items, the maximum value \( j \) for which `dp[j]` is less than or equal to \( W \) is the solution. This is found by iterating from the highest possible value down to zero.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    W = int(data[1])
    items = []
    total_val = 0
    index = 2
    for i in range(n):
        w = int(data[index])
        v = int(data[index+1])
        index += 2
        items.append((w, v))
        total_val += v

    INF = 10**18
    dp = [INF] * (total_val + 1)
    dp[0] = 0

    for weight, val in items:
        for j in range(total_val, val - 1, -1):
            if dp[j - val] + weight < dp[j]:
                dp[j] = dp[j - val] + weight

    ans = 0
    for j in range(total_val, -1, -1):
        if dp[j] <= W:
            ans = j
            break

    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of items) and \( W \) (weight capacity). The subsequent lines contain the weight and value of each item.
2. **Initialization**: The `total_val` is the sum of all item values, which sets the upper bound for our DP array. The DP array is initialized to a large number (infinity) except for `dp[0]` which is 0.
3. **Processing Items**: For each item, the DP array is updated in reverse order (from `total_val` down to the item's value). This ensures that each item is only used once in the knapsack.
4. **Finding Maximum Value**: After processing all items, the solution is found by scanning the DP array from the highest value down to zero. The first value \( j \) where `dp[j]` (minimum weight) is \( \leq W \) is the answer, representing the maximum achievable value within the weight constraint.

This approach efficiently handles the large weight constraint by leveraging the relatively small total value of items, making it feasible within the problem constraints.