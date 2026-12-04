Here's a complete Python 3 program that solves the problem of calculating the total sum of the decimal digits for every integer from 1 to n, and then outputs the result modulo \(10^9 + 7\).

```python
def digit_sum(n):
    total_sum = 0
    for i in range(1, n + 1):
        total_sum += sum(int(digit) for digit in str(i))
    return total_sum

def main():
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    
    MOD = 10**9 + 7
    result = digit_sum(n) % MOD
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Function `digit_sum(n)`**: This function computes the total sum of the decimal digits for all integers from 1 to n. It iterates through each integer, converts it to a string to access each digit, converts each digit back to an integer, and sums them up.

2. **Main Function**:
   - It reads the integer input `n` from standard input.
   - It defines the modulo constant \(10^9 + 7\).
   - It calls the `digit_sum` function and computes the result modulo \(10^9 + 7\).
   - Finally, it prints the result.

### Input/Output:
- The program expects input via standard input and will output the result directly to standard output. You can test it by providing an integer value for `n` within the specified range. 

### Performance:
This solution is efficient for the given constraints (1 ≤ n ≤ 10^6) and should run within a reasonable time frame for the maximum input size.