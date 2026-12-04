```python
def count_pairs(n):
    """
    Count the number of ordered pairs (a, b) of positive integers that satisfy a * b <= n.

    Args:
        n (int): The maximum area.

    Returns:
        int: The number of pairs.
    """
    count = 0
    for a in range(1, n + 1):
        # For each a, count the number of b's that satisfy a * b <= n
        count += n // a
    return count

def main():
    # Read the input
    n = int(input())

    # Count the pairs
    pairs = count_pairs(n)

    # Print the result
    print(pairs)

if __name__ == "__main__":
    main()
```