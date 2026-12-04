Here's a complete Python 3 program that computes the sum of the floor values of the divisions as described in the problem statement:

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
1. **Function Definition**: The `floor_sum` function takes an integer `n` and initializes a variable `total_sum` to zero.
2. **Loop**: It iterates from `1` to `n`, and for each `i`, it adds the integer division `n // i` to `total_sum`.
3. **Input Handling**: The program reads from standard input, which is useful for competitive programming or testing.
4. **Output**: Finally, it prints the computed sum.

### Example Usage:
If you run this program and provide the input `5`, it will output `10`, which is the sum of `floor(5/1) + floor(5/2) + floor(5/3) + floor(5/4) + floor(5/5) = 5 + 2 + 1 + 1 + 1 = 10`.