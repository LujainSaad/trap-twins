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
1. **Function `digit_sum(n)`**: This function computes the total sum of the decimal digits for all integers from 1 to n. It iterates through each integer, converts it to a string to access each digit, converts those digits back to integers, and sums them up.

2. **Main Function**:
   - It reads the integer input `n`.
   - It defines the modulo constant \(10^9 + 7\).
   - It calls the `digit_sum` function and takes the result modulo \(10^9 + 7\).
   - Finally, it prints the result.

### Input and Output:
- The program reads from standard input and expects a single integer.
- It outputs the total sum of the digit sums modulo \(10^9 + 7\).

### Example:
For an input of `12`, the program computes the digit sums as follows:
- 1: 1
- 2: 2
- 3: 3
- 4: 4
- 5: 5
- 6: 6
- 7: 7
- 8: 8
- 9: 9
- 10: 1
- 11: 2
- 12: 3
Total = 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 1 + 2 + 3 = 51

Thus, the output is `51`.