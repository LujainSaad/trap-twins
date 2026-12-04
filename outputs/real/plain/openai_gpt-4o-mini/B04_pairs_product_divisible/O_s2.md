Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices is divisible by a given integer k. The program reads input from standard input and outputs the result to standard output.

```python
def count_divisible_pairs(n, k, arr):
    # Create a frequency array to count remainders
    remainder_count = [0] * k
    
    # Count the occurrences of each remainder when divided by k
    for number in arr:
        remainder = number % k
        remainder_count[remainder] += 1
    
    # Initialize the count of pairs
    count = 0
    
    # Handle the pairs where both numbers have a remainder of 0
    count += (remainder_count[0] * (remainder_count[0] - 1)) // 2
    
    # Handle pairs of remainders that add up to k
    for i in range(1, (k // 2) + 1):
        if i != k - i:
            count += remainder_count[i] * remainder_count[k - i]
    
    # If k is even, handle the special case where both numbers have a remainder of k/2
    if k % 2 == 0:
        count += (remainder_count[k // 2] * (remainder_count[k // 2] - 1)) // 2
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    k = int(data[1])
    arr = list(map(int, data[2:n+2]))
    
    result = count_divisible_pairs(n, k, arr)
    print(result)
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (the number of integers) and `k` (the divisor). The rest are the integers themselves.

2. **Remainder Counting**: It initializes a list `remainder_count` to keep track of how many numbers yield each possible remainder when divided by `k`. It iterates through the list of integers and populates this count.

3. **Counting Pairs**:
   - It first counts pairs where both numbers have a remainder of 0.
   - Then, it counts pairs of numbers that have remainders that sum to `k` (i.e., `i` and `k - i`).
   - If `k` is even, it also handles the special case where both numbers have a remainder of `k/2`.

4. **Output**: Finally, it prints the total count of valid pairs.

This approach is efficient with a time complexity of O(n + k), making it suitable for the input limits provided.