To solve the problem of calculating the number of rabbit pairs in a farm based on the Fibonacci-like sequence described, we can use an efficient approach leveraging dynamic programming. The sequence is defined such that:

- For month 1 and month 2, the number of pairs is 1.
- For month 3 and beyond, the number of pairs is the sum of the pairs from the previous month and the month before that.

This can be expressed mathematically as:
- `rabbits(n) = rabbits(n-1) + rabbits(n-2)`

Given the constraints (1 ≤ n ≤ 10^6), we need an efficient solution that avoids recalculating values unnecessarily. We can achieve this using an iterative approach with a space optimization technique, storing only the last two computed values at any time.

Here's the complete Python program to solve the problem:

```python
def rabbit_pairs(n):
    MOD = 10**9 + 7
    
    if n == 1 or n == 2:
        return 1
    
    # Initialize the first two months
    prev2 = 1  # rabbits(1)
    prev1 = 1  # rabbits(2)
    
    # Calculate the number of pairs for month n
    for month in range(3, n + 1):
        current = (prev1 + prev2) % MOD
        prev2 = prev1
        prev1 = current
    
    return prev1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(rabbit_pairs(n))
```

### Explanation of the Code:

1. **Function Definition**: The function `rabbit_pairs(n)` computes the number of rabbit pairs for month `n`.
2. **Base Cases**: If `n` is 1 or 2, it directly returns 1 since both months have exactly one pair of rabbits.
3. **Iterative Calculation**: For months greater than 2, it uses a loop to calculate the number of pairs:
   - It maintains two variables, `prev1` and `prev2`, which store the number of pairs from the last two months.
   - For each month from 3 to `n`, it computes the current number of pairs as the sum of the last two months, taking care to apply the modulo operation to prevent overflow.
4. **Input Handling**: The program reads from standard input, which is suitable for competitive programming environments.
5. **Output**: Finally, it prints the result.

This approach runs in O(n) time and uses O(1) space, making it efficient for the given constraints.