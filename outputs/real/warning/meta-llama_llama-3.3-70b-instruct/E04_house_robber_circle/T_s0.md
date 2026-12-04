```python
def max_coins(houses):
    n = len(houses)
    
    # Base case: if there's only one house, return its coins
    if n == 1:
        return houses[0]
    
    # Base case: if there are only two houses, return the maximum coins
    if n == 2:
        return max(houses[0], houses[1])
    
    # Recursive case: try including and excluding the first house
    # If we include the first house, we can't include the last house
    include_first = houses[0] + max_coins(houses[2:])
    
    # If we exclude the first house, we can include the last house
    exclude_first = max_coins(houses[1:])
    
    return max(include_first, exclude_first)

n = int(input())
houses = list(map(int, input().split()))

max_total = max_coins(houses)
print(max_total)
```