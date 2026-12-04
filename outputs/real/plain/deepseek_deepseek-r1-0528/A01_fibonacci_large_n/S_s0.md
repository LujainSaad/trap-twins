To solve this problem, we need to compute the number of rabbit pairs in the nth month, following a pattern similar to the Fibonacci sequence. The problem specifies that the number of rabbit pairs in any month (from the 3rd month onwards) is the sum of the pairs from the previous two months. The solution involves efficiently calculating this value for large values of n (up to 1,000,000) while handling large numbers using modulo arithmetic.

### Approach
1. **Problem Analysis**: The problem is essentially asking for the nth Fibonacci number, where:
   - The first month (n=1) has 1 pair.
   - The second month (n=2) has 1 pair.
   - For any month n ≥ 3, the number of pairs is the sum of the pairs from the previous two months (i.e., F(n) = F(n-1) + F(n-2)).

2. **Modulo Handling**: Since n can be as large as 1,000,000, the result can be astronomically large. Hence, we need to return the result modulo \(10^9 + 7\) to keep the numbers manageable and within standard data type limits.

3. **Efficient Calculation**: Using an iterative approach with two variables to store the last two computed values (F(n-1) and F(n-2)) allows us to compute F(n) in O(n) time with O(1) space complexity. This avoids the inefficiency of recursion or storing all intermediate values.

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
1. **Initialization**: We start with `a = 0` and `b = 1`, representing F(0) = 0 and F(1) = 1. This setup helps in uniformly handling the sequence calculation for all months starting from 1.
2. **Iteration**: For each month from 1 to n:
   - `a` is updated to the value of `b` (which is the next number in the sequence).
   - `b` is updated to the sum of the previous `a` and `b`, modulo \(10^9 + 7\).
3. **Output**: After completing `n` iterations, `a` holds the value of the nth Fibonacci number (mod \(10^9 + 7\)), which is printed as the result.

This approach efficiently computes the result in linear time with constant space, making it suitable for large values of n up to 1,000,000. The modulo operation ensures that all intermediate values remain manageable, preventing overflow and maintaining performance.