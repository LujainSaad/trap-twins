Here's a complete Python program that solves the problem of calculating the sum of the digits of all integers from 1 to n, and then outputs the result modulo \(10^9 + 7\).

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
1. **Function `sum_of_digits(n)`**: This function calculates the sum of the digits for each integer from 1 to n. It iterates through each number, converts it to a string to access each digit, converts those digits back to integers, and sums them up.

2. **Main Function**:
   - Reads the input value of `n`.
   - Defines the modulo constant \(10^9 + 7\).
   - Calls the `sum_of_digits` function to get the total sum of digits and takes the result modulo \(10^9 + 7\).
   - Prints the final result.

### Performance:
This solution is straightforward but may not be optimal for the upper limit of \(n = 10^6\) due to the nested operations involved in summing the digits. However, it is simple and clear for understanding the problem. For larger values of `n`, further optimization techniques could be considered.