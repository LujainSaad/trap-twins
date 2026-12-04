Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the product of the elements at those indices is divisible by a given integer k. The program efficiently computes the result using modular arithmetic and a counting approach.

```python
def count_divisible_pairs(n, k, a):
    # Count occurrences of each remainder when divided by k
    remainder_count = [0] * k
    
    for number in a:
        remainder = number % k
        remainder_count[remainder] += 1
    
    count = 0
    
    # Count pairs (i, j) such that (ai * aj) % k == 0
    for r1 in range(k):
        if remainder_count[r1] == 0:
            continue
        for r2 in range(r1, k):
            if remainder_count[r2] == 0:
                continue
            if (r1 * r2) % k == 0:
                if r1 == r2:
                    # Choose 2 out of remainder_count[r1]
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

### Explanation:
1. **Input Reading**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (the number of integers) and `k` (the divisor). The rest are the integers themselves.

2. **Remainder Counting**: It initializes a list `remainder_count` to keep track of how many numbers yield each possible remainder when divided by `k`. This is done in a single pass through the list of integers.

3. **Pair Counting**: The program then iterates through all possible pairs of remainders. For each pair `(r1, r2)`, it checks if their product is divisible by `k`. If they are the same, it counts combinations of pairs from that remainder; if they are different, it counts the product of their counts.

4. **Output**: Finally, the result is printed.

This approach is efficient, operating in O(n + k^2) time complexity, which is manageable given the constraints.