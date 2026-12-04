```python
def count_ways(n, k, a):
    """
    Count the number of ways to pick a non-empty run of consecutive stops 
    so that the inspector counts exactly K tickets.

    Args:
    n (int): The number of stops.
    k (int): The target number of tickets.
    a (list): A list of the number of passengers buying a ticket at each stop.

    Returns:
    int: The number of ways to pick the run.
    """
    ways = 0
    for i in range(n):
        total = 0
        for j in range(i, n):
            total += a[j]
            if total == k:
                ways += 1
            if total > k:
                break
    return ways

def main():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    ways = count_ways(n, k, a)
    print(ways)

if __name__ == "__main__":
    main()
```