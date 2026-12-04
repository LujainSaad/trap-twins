Here's a complete Python program that solves the problem of calculating the number of rabbit pairs on a farm based on the given rules. The program reads an integer input `n`, representing the month, and outputs the number of rabbit pairs in that month modulo \(10^9 + 7\).

```python
def rabbit_pairs(n):
    MOD = 10**9 + 7
    
    if n == 1 or n == 2:
        return 1
    
    # Initialize the first two months
    prev2 = 1  # Month 1
    prev1 = 1  # Month 2
    
    # Calculate the number of pairs for months 3 to n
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

### Explanation:
1. **Function Definition**: The function `rabbit_pairs(n)` computes the number of rabbit pairs for month `n`.
2. **Base Cases**: If `n` is 1 or 2, it directly returns 1 since there is only one pair of rabbits in those months.
3. **Dynamic Programming Approach**: For months greater than 2, it uses a loop to calculate the number of pairs based on the previous two months:
   - `prev2` holds the number of pairs from two months ago.
   - `prev1` holds the number of pairs from the previous month.
   - The current month's pairs are calculated as the sum of the previous two months' pairs, and the result is taken modulo \(10^9 + 7\).
4. **Input Handling**: The program reads from standard input, which is suitable for competitive programming environments.
5. **Output**: Finally, it prints the result.

This program efficiently computes the result in O(n) time and uses O(1) space, making it suitable for the input constraint \(1 \leq n \leq 10^6\).