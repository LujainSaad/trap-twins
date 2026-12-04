```python
def sum_of_digits(n):
    """Calculate the sum of digits of a number."""
    return sum(int(digit) for digit in str(n))

def calculate_total_sum(n):
    """Calculate the total sum of digits for numbers from 1 to n."""
    total_sum = 0
    for i in range(1, n + 1):
        total_sum += sum_of_digits(i)
    return total_sum % (10**9 + 7)

def main():
    n = int(input())
    result = calculate_total_sum(n)
    print(result)

if __name__ == "__main__":
    main()
```