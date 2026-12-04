Here's a complete Python program that solves the problem of counting pairs of indices `(i, j)` such that the product `ai * aj` is divisible by `k`. The program reads input from standard input and outputs the result to standard output.

```python
def count_divisible_pairs(n, k, a):
    # Count occurrences of each remainder when divided by k
    remainder_count = [0] * k
    
    for number in a:
        remainder_count[number % k] += 1
    
    count = 0
    
    # Count pairs (i, j) where i < j
    for r1 in range(k):
        if remainder_count[r1] == 0:
            continue
        for r2 in range(r1, k):
            if remainder_count[r2] == 0:
                continue
            if (r1 * r2) % k == 0:
                if r1 == r2:
                    # Choose 2 from remainder_count[r1]
                    count += (remainder_count[r1] * (remainder_count[r1] - 1)) // 2
                else:
                    count += remainder_count[r1] * remainder_count[r2]
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    k = int(data[1])
    a = list(map(int, data[2:n+2]))
    
    result = count_divisible_pairs(n, k, a)
    print(result)
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (the number of integers) and `k` (the divisor). The rest are the integers themselves.

2. **Remainder Counting**: We create an array `remainder_count` to keep track of how many numbers yield each possible remainder when divided by `k`. This allows us to efficiently count how many pairs can be formed.

3. **Pair Counting**: We iterate through all pairs of remainders `(r1, r2)`:
   - If both remainders are non-zero, we check if their product modulo `k` is zero.
   - If they are the same (i.e., `r1 == r2`), we calculate the number of ways to choose 2 from that count using the combination formula.
   - If they are different, we simply multiply the counts of the two remainders.

4. **Output**: Finally, the result is printed.

This approach is efficient and works within the constraints provided, ensuring that we can handle the maximum input sizes effectively.