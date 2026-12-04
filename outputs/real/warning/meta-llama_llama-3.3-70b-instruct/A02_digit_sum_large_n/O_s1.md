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

n = int(input())
result = total_digit_sum(n)
print(result)
```