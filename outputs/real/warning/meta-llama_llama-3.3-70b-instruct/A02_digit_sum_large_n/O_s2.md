```python
def sum_of_digits(n):
    """Compute the sum of decimal digits of n."""
    return sum(int(digit) for digit in str(n))

def main():
    """Read an integer n from standard input and print the total of all digit sums modulo 10^9 + 7."""
    n = int(input())
    total = sum(sum_of_digits(i) for i in range(1, n + 1))
    modulo = 10**9 + 7
    print(total % modulo)

if __name__ == "__main__":
    main()
```