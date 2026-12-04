Here's a complete Python program that solves the problem of computing the sum of the floor values of `n/i` for `i` from `1` to `n`. The program efficiently calculates the result using a mathematical approach to avoid iterating through all integers up to `n`, which is crucial for large values of `n` (up to 10^6).

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        # Calculate the maximum value of j such that floor(n/j) is the same
        j = n // i
        # The next i where the floor value would change
        next_i = n // j + 1
        
        # Add the contribution of all i's from current i to next_i - 1
        total_sum += j * (next_i - i)
        
        # Move to the next segment
        i = next_i
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = floor_sum(n)
    print(result)
```

### Explanation:
1. **Function Definition**: The function `floor_sum(n)` computes the desired sum.
2. **Looping through i**: We start with `i = 1` and loop until `i` exceeds `n`.
3. **Calculating j**: For each `i`, we calculate `j = n // i`, which gives the floor value.
4. **Finding next_i**: We determine `next_i`, which is the next integer where the floor value would change. This is calculated as `n // j + 1`.
5. **Summing Contributions**: We add the contribution of all integers from `i` to `next_i - 1` in one go, which is `j * (next_i - i)`.
6. **Updating i**: We then update `i` to `next_i` to continue the process.
7. **Input Handling**: The program reads from standard input and prints the result.

This approach is efficient and runs in approximately O(√n) time, making it suitable for the upper limit of `n = 10^6`.