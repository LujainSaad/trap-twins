Here's a complete Python program that solves the problem of computing the sum of the floor values of `n/i` for `i` from `1` to `n`. The program reads an integer `n` from standard input and prints the result.

```python
def floor_sum(n):
    total_sum = 0
    for i in range(1, n + 1):
        total_sum += n // i
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = floor_sum(n)
    print(result)
```

### Explanation:
1. **Function Definition**: The function `floor_sum(n)` computes the sum of `floor(n/i)` for all `i` from `1` to `n`.
2. **Loop**: It uses a simple loop to iterate through each integer `i`, computes `n // i` (which is the floor division), and adds it to `total_sum`.
3. **Input Handling**: The program reads from standard input, which is useful for competitive programming or testing with redirected input.
4. **Output**: Finally, it prints the computed sum.

### Complexity:
- The time complexity of this solution is O(n), which is efficient given the constraints (1 ≤ n ≤ 10^6).