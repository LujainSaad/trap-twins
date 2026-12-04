```python
def solve(n, k, a):
    """
    Calculate the number of ways the inspector can pick a run of consecutive stops
    so that he counts exactly K tickets.

    Args:
    n (int): The number of stops.
    k (int): The target number of tickets.
    a (list): A list of the number of passengers buying a ticket at each stop.

    Returns:
    int: The number of ways the inspector can pick a run of consecutive stops.
    """
    count = 0
    for i in range(n):
        total = 0
        for j in range(i, n):
            total += a[j]
            if total == k:
                count += 1
            if total > k:
                break
    return count

def main():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    print(solve(n, k, a))

if __name__ == "__main__":
    main()
```