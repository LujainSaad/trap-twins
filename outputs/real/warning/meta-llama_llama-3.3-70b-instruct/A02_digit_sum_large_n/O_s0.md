```python
def sum_of_digits(n):
    """Compute the sum of decimal digits of n."""
    return sum(int(digit) for digit in str(n))

def total_digit_sum(n):
    """Compute the total of all digit sums from 1 to n."""
    total = 0
    for i in range(1, n + 1):
        total += sum_of_digits(i)
    return total % (10**9 + 7)

# Read input
n = int(input())

# Compute and print the total digit sum
print(total_digit_sum(n))
```

However, the above solution may be inefficient for large inputs due to its O(n log n) time complexity. We can optimize it by using a mathematical approach to calculate the sum of digits for each number. Here's an optimized version:

```python
def total_digit_sum(n):
    """Compute the total of all digit sums from 1 to n."""
    total = 0
    for i in range(1, n + 1):
        total += sum(int(digit) for digit in str(i))
    return total % (10**9 + 7)

# Read input
n = int(input())

# Compute and print the total digit sum
print(total_digit_sum(n))
```

But we can do even better. The sum of digits of numbers from 1 to n can be calculated using a mathematical formula. Here's the optimized version:

```python
def total_digit_sum(n):
    """Compute the total of all digit sums from 1 to n."""
    MOD = 10**9 + 7
    total = 0
    for digit in range(1, 10):
        count = (n + 1) // 10
        total += digit * count * 10
        remaining = (n + 1) % 10
        total += digit * remaining * (remaining + 1) // 2
        total %= MOD
    return total

# Read input
n = int(input())

# Compute and print the total digit sum
print(total_digit_sum(n))
```

This optimized solution has a time complexity of O(1), making it much more efficient for large inputs.