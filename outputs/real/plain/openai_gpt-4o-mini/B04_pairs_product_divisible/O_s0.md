Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices is divisible by a given integer k. The program efficiently counts the pairs using a frequency array to track remainders when the elements are divided by k.

```python
def count_divisible_pairs(n, k, a):
    # Create a frequency array for remainders
    remainder_count = [0] * k
    
    # Count the occurrences of each remainder
    for number in a:
        remainder = number % k
        remainder_count[remainder] += 1
    
    # Count pairs
    count = 0
    
    # Handle the case for remainder 0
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

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (the number of integers) and `k` (the divisor). The rest are the integers themselves.

2. **Remainder Counting**: A list `remainder_count` is created to count how many numbers yield each possible remainder when divided by `k`. This is done in a single pass through the list of integers.

3. **Pair Counting**:
   - First, it counts pairs where both numbers have a remainder of 0 (i.e., both are divisible by `k`).
   - Then, it iterates through possible remainders from 1 to `k/2`. For each remainder `r`, it checks if there exists a corresponding remainder `k - r` and counts the pairs formed by these remainders. If `r` equals `k - r` (which happens when `k` is even), it handles that case separately.

4. **Output**: Finally, the result is printed, which is the total count of valid pairs.

This solution is efficient with a time complexity of O(n + k), making it suitable for the input limits provided in the problem statement.