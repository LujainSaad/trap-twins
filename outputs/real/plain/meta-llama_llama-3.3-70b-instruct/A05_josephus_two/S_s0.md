```python
def josephus(n):
    """Solve the Josephus problem for n children."""
    if n == 1:
        return 1 elif n % 2 == 0:
        return 2 * josephus(n // 2) - 1
    else:
        return 2 * josephus((n - 1) // 2) + 1

# Read the number of children from standard input
n = int(input())

# Calculate and print the number of the last child
print(josephus(n))
```