To solve this problem, we need to compute the number of rabbit pairs in the nth month, following a specific growth pattern. The problem is essentially about calculating the nth Fibonacci number, where each month's rabbit pairs are derived from the sum of the pairs from the previous two months. The solution must efficiently handle large values of n (up to 10^6) and return the result modulo 10^9 + 7.

### Approach
1. **Problem Analysis**: The problem describes a classic Fibonacci sequence starting with 1 pair in month 1 and 1 pair in month 2. For each subsequent month (n ≥ 3), the number of pairs is the sum of the pairs from the previous two months. This directly translates to computing the nth Fibonacci number.
2. **Efficiency Consideration**: Given that n can be as large as 10^6, an efficient O(n) approach is suitable. We use an iterative method to compute the Fibonacci numbers, which is both time and space efficient (O(1) space).
3. **Modulo Operation**: Since the result can be very large, we take modulo 10^9 + 7 at each step during the computation to prevent integer overflow and ensure the result fits within standard data types.

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    a, b = 0, 1
    for _ in range(n):
        a, b = b, (a + b) % mod
    print(a)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start with `a = 0` and `b = 1`, representing the 0th and 1st Fibonacci numbers respectively.
2. **Iteration**: For each month from 1 to n, we update the values:
   - `a` is set to the value of `b` (the previous month's pairs).
   - `b` is set to the sum of the old `a` and `b`, taken modulo 10^9 + 7 to manage large numbers.
3. **Output**: After `n` iterations, `a` holds the nth Fibonacci number, which is printed as the result.

This approach efficiently computes the desired result in linear time with constant space, making it optimal for the given constraints. The modulo operation ensures that all intermediate and final values remain within manageable limits.