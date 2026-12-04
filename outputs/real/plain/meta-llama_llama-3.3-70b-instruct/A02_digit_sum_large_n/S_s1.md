```python
def sum_of_digits(n):
    """Calculate the sum of digits of a number."""
    return sum(int(digit) for digit in str(n))

def main():
    """Read input, calculate the sum of sums of digits, and print the result."""
    n = int(input())
    total_sum = sum(sum_of_digits(i) for i in range(1, n + 1))
    modulo = 10**9 + 7
    print(total_sum % modulo)

if __name__ == "__main__":
    main()
```