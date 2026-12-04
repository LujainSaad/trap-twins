Here's a complete Python program that solves the problem of counting pairs of indices `(i, j)` such that the product of the elements at those indices is divisible by a given integer `k`. The program efficiently counts the pairs by leveraging the properties of modular arithmetic.

```python
def count_divisible_pairs(n, k, a):
    # Count the frequency of each remainder when divided by k
    remainder_count = [0] * k
    
    for number in a:
        remainder = number % k
        remainder_count[remainder] += 1
    
    count = 0
    
    # Count pairs for remainder 0
    count += (remainder_count[0] * (remainder_count[0] - 1)) // 2
    
    # Count pairs for other remainders
    for r in range(1, (k // 2) + 1):
        if r == k - r:  # Special case when k is even and r is k/2
            count += (remainder_count[r] * (remainder_count[r] - 1)) // 2
        else:
            count += remainder_count[r] * remainder_count[k - r]
    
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

1. **Input Reading**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (the number of integers) and `k` (the divisor). The subsequent values are the integers themselves.

2. **Remainder Counting**: The program initializes a list `remainder_count` to keep track of how many numbers yield each possible remainder when divided by `k`. It iterates through the list of integers and increments the count for the corresponding remainder.

3. **Pair Counting**:
   - For the remainder `0`, pairs can be formed from the numbers that are multiples of `k`. The number of ways to choose 2 from `x` items is given by the combination formula `x * (x - 1) / 2`.
   - For other remainders, it counts pairs of numbers whose remainders sum to `k`. This is done by pairing `r` with `k - r`. Special care is taken when `r` equals `k/2` (if `k` is even) because those numbers can only pair with themselves.

4. **Output**: Finally, the program prints the total count of valid pairs.

This solution is efficient and works within the constraints provided, ensuring that it can handle the maximum input sizes effectively.