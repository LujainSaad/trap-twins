```python
def calculate_sum(n):
    """
    Calculate the sum of the sums of digits of all numbers from 1 to n.

    Args:
    n (int): The upper limit.

    Returns:
    int: The sum of the sums of digits modulo 10^9 + 7.
    """
    MOD = 10**9 + 7
    total_sum = 0

    for i in range(1, n + 1):
        # Calculate the sum of digits of the current number
        digit_sum = sum(int(digit) for digit in str(i))
        total_sum = (total_sum + digit_sum) % MOD

    return total_sum


def main():
    # Read the input from standard input
    n = int(input())

    # Calculate and print the result
    result = calculate_sum(n)
    print(result)


if __name__ == "__main__":
    main()
```