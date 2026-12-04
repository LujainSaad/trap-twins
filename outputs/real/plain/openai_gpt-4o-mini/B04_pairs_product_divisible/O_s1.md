Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices is divisible by a given integer k. The program reads input from standard input and outputs the result to standard output.

```python
def count_divisible_pairs(n, k, a):
    # Create a frequency array for remainders
    remainder_count = [0] * k
    
    # Count occurrences of each remainder when divided by k
    for number in a:
        remainder = number % k
        remainder_count[remainder] += 1
    
    # Count pairs
    count = 0
    
    # Handle the case where both numbers have a remainder of 0
    count += (remainder_count[0] * (remainder_count[0] - 1)) // 2
    
    # Handle pairs of remainders that sum to k
    for r in range(1, (k // 2) + 1):
        if r == k - r:  # Special case when k is even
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

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (number of integers) and `k` (the divisor). The rest are the integers themselves.

2. **Remainder Counting**: It initializes a list `remainder_count` to keep track of how many numbers yield each possible remainder when divided by `k`. It iterates through the list of integers, calculating the remainder for each and updating the count.

3. **Pair Counting**:
   - It first counts pairs where both numbers have a remainder of 0, since their sum will also be divisible by `k`.
   - Then, it checks pairs of remainders that together sum to `k`. For each remainder `r`, it pairs it with `k - r`. If `r` equals `k - r` (which happens when `k` is even), it handles that case separately.

4. **Output**: Finally, it prints the total count of valid pairs.

This solution is efficient and works within the constraints provided, making it suitable for large inputs.