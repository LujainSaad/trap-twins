```python
def digit_sum_total(n):
    """
    Compute the total sum of decimal digits for all integers from 1 to n, 
    modulo 10^9 + 7.

    Args:
    n (int): The upper limit (inclusive).

    Returns:
    int: The total sum of decimal digits modulo 10^9 + 7.
    """
    MOD = 10**9 + 7
    total = 0

    # Convert n to string to easily access each digit
    str_n = str(n)

    # Iterate over each digit position (from least significant to most)
    for i in range(len(str_n)):
        # Calculate the number of times each digit appears in this position
        # across all numbers from 1 to n
        count = (int(str_n[i]) * (10**(len(str_n) - i - 1))) + \
                ((10**(len(str_n) - i - 1)) * (10**i - 1) // 9)

        # Calculate the sum of digits in this position across all numbers
        digit_sum = (count * (count - 1) // 2) % MOD + \
                    (count * 45) % MOD

        # Add the sum of digits in this position to the total
        total = (total + digit_sum) % MOD

    return total


if __name__ == "__main__":
    n = int(input())
    result = digit_sum_total(n)
    print(result)
```