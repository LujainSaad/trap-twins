Here is a complete Python 3 program that solves the problem of calculating the sum of the digits of all integers from 1 to n, and then outputs the result modulo \(10^9 + 7\).

```python
def sum_of_digits(n):
    total_sum = 0
    for i in range(1, n + 1):
        total_sum += sum(int(digit) for digit in str(i))
    return total_sum

def main():
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    
    MOD = 10**9 + 7
    result = sum_of_digits(n) % MOD
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Function `sum_of_digits(n)`**: This function calculates the total sum of the digits of all integers from 1 to n. It iterates through each integer, converts it to a string to access each digit, converts those digits back to integers, and sums them up.

2. **Main Function**:
   - It reads the input value for `n`.
   - It defines the modulo constant \(10^9 + 7\).
   - It calls the `sum_of_digits` function and computes the result modulo \(10^9 + 7\).
   - Finally, it prints the result.

### Performance:
This solution works well for the upper limit \(n = 10^6\) since it efficiently calculates the sum of digits using string manipulation and list comprehension. However, for very large values of n, optimizations may be necessary to improve performance.