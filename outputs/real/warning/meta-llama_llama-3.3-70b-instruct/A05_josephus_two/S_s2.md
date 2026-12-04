```python
def josephus(n):
    """Solve the Josephus problem for n people."""
    if n == 1:
        return 1
    elif n % 2 == 0:
        return 2 * josephus(n // 2) - 1
    else:
        return 2 * josephus((n - 1) // 2) + 1

n = int(input())
print(josephus(n))
```