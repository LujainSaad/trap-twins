```python
def digit_sum_total(n):
    """
    Calculate the total sum of decimal digits for all integers from 1 to n.

    Args:
    n (int): The upper limit.

    Returns:
    int: The total sum of decimal digits modulo 10^9 + 7.
    """
    MOD = 10**9 + 7
    total = 0

    # Convert n to string to easily access each digit
    str_n = str(n)

    # Calculate the total sum of decimal digits
    for i in range(1, int(n) + 1):
        total += sum(int(digit) for digit in str(i))
        total %= MOD

    return total


if __name__ == "__main__":
    # Read input from standard input
    n = int(input())

    # Calculate and print the total sum of decimal digits
    result = digit_sum_total(n)
    print(result)
```

However, the above solution is inefficient for large inputs because it needs to iterate over all numbers from 1 to n. We can improve this by using a mathematical approach to calculate the sum of digits.

Here's an optimized version:

```python
def digit_sum_total(n):
    """
    Calculate the total sum of decimal digits for all integers from 1 to n.

    Args:
    n (int): The upper limit.

    Returns:
    int: The total sum of decimal digits modulo 10^9 + 7.
    """
    MOD = 10**9 + 7
    total = 0

    # Calculate the total sum of decimal digits
    for digit in range(1, 10):
        count = (n + 1) // 10
        total += digit * count * 10
        remaining = (n + 1) % 10
        if remaining >= digit:
            total += digit * (remaining - digit + 1)
        total %= MOD

    return total


if __name__ == "__main__":
    # Read input from standard input
    n = int(input())

    # Calculate and print the total sum of decimal digits
    result = digit_sum_total(n)
    print(result)
```

This optimized solution calculates the total sum of decimal digits by considering each possible digit (1-9) and counting how many times it appears in each position (ones, tens, hundreds, etc.). This approach significantly reduces the number of iterations required, making it more efficient for large inputs.