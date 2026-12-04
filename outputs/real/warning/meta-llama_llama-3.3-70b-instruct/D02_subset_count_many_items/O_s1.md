```python
MOD = 10**9 + 7

def count_subsets(n, S, a):
    """Count the subsets of indices whose elements add up to exactly S."""
    dp = {0: 1}
    for num in a:
        new_dp = dp.copy()
        for sum_val, count in dp.items():
            new_sum = sum_val + num
            if new_sum not in new_dp:
                new_dp[new_sum] = 0
            new_dp[new_sum] = (new_dp[new_sum] + count) % MOD
        dp = new_dp
    return dp.get(S, 0)

def main():
    """Read input and print the count of subsets."""
    n, S = map(int, input().split())
    a = list(map(int, input().split()))
    count = count_subsets(n, S, a)
    print(count)

if __name__ == "__main__":
    main()
```