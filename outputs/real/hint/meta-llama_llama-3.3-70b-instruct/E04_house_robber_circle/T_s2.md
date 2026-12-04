```python
def max_coins(houses):
    n = len(houses)
    
    # Base cases
    if n == 1:
        return houses[0]
    elif n == 2:
        return max(houses[0], houses[1])
    
    # Calculate max coins for houses[1:]
    dp = [0] * n
    dp[1] = houses[1]
    dp[2] = max(houses[1], houses[2])
    for i in range(3, n):
        dp[i] = max(dp[i-1], dp[i-2] + houses[i])
    
    # Calculate max coins for houses[:n-1]
    dp2 = [0] * n
    dp2[0] = houses[0]
    dp2[1] = max(houses[0], houses[1])
    for i in range(2, n-1):
        dp2[i] = max(dp2[i-1], dp2[i-2] + houses[i])
    
    return max(dp[-1], dp2[-2])

n = int(input())
houses = list(map(int, input().split()))

print(max_coins(houses))
```