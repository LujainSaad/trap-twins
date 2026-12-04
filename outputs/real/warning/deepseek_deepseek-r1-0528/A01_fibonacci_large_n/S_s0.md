
To solve this problem, we need to compute the number of rabbit pairs in the nth month based on a specific breeding pattern. The problem essentially describes the Fibonacci sequence, where each month's rabbit pairs are the sum of the pairs from the previous two months. The challenge is to compute this efficiently for large values of n (up to 10^6) while handling large numbers using modulo 10^9 + 7.

### Approach
1. **Problem Analysis**: The problem states that in month 1 and month 2, there is exactly one pair of rabbits. From month 3 onwards, the number of pairs in any month is the sum of the pairs from the previous month and the pairs from two months prior. This pattern matches the Fibonacci sequence, where:
   - F(1) = 1
   - F(2) = 1
   - F(n) = F(n-1) + F(n-2) for n >= 3

2. **Intuition**: The Fibonacci sequence grows exponentially, so directly computing F(n) for large n (up to 10^6) using recursion or naive iteration would be infeasible due to time and space constraints. Instead, we use an iterative approach with constant space complexity, storing only the last two values to compute the next value in the sequence.

3. **Algorithm Selection**: We use an iterative method to compute the Fibonacci number for the nth month. We initialize two variables, `a` and `b`, to represent F(0) = 0 and F(1) = 1. For each iteration from 1 to n, we update these variables to the next pair in the sequence, taking modulo 10^9 + 7 at each step to prevent integer overflow and keep numbers manageable.

4. **Complexity Analysis**: The algorithm runs in O(n) time, as it performs n iterations to compute the nth Fibonacci number. The space complexity is O(1) since we only store the last two values at any point.

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    a, b = 0, 1
    for _ in range(n):
        a, b = b, (a + b) % mod
    print(a)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: We start with `a = 0` (representing F(0)) and `b = 1` (representing F(1)).
2. **Iteration**: For each month from 1 to n:
   - Update `a` to the value of `b` (the next Fibonacci number in sequence).
   - Update `b` to the sum of the previous `a` and `b`, modulo 10^9 + 7. This ensures that `b` stays within manageable limits and avoids overflow.
3. **Output**: After completing n iterations, `a` holds the value of F(n), which is printed as the result.

This approach efficiently computes the nth Fibonacci number in linear time with constant space, making it suitable for large values of n up to 10^6. The modulo operation ensures that all intermediate and final results are within the constraints of standard integer sizes.