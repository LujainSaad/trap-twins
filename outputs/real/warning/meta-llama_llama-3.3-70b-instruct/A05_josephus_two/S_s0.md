```python
def last_child(n):
    """Returns the number of the last child in the Josephus problem."""
    if n == 1:
        return 1
    elif n % 2 == 0:
        return 2 * last_child(n // 2) - 1
    else:
        return 2 * last_child((n - 1) // 2) + 1

n = int(input())
print(last_child(n))
```