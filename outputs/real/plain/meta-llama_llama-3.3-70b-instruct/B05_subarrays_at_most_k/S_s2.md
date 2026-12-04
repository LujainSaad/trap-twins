```python
def count_ways(n, k, tickets):
    """
    Count the number of ways to pick a non-empty run of consecutive stops 
    so that the total number of tickets sold is exactly K.

    Args:
    n (int): The number of stops.
    k (int): The target number of tickets.
    tickets (list): A list of the number of tickets sold at each stop.

    Returns:
    int: The number of ways to pick the run.
    """
    ways = 0
    for i in range(n):
        total = 0
        for j in range(i, n):
            total += tickets[j]
            if total == k:
                ways += 1
            if total > k:
                break
    return ways

def main():
    n, k = map(int, input().split())
    tickets = list(map(int, input().split()))
    ways = count_ways(n, k, tickets)
    print(ways)

if __name__ == "__main__":
    main()
```