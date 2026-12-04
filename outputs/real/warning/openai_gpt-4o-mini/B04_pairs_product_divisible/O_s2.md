To solve the problem of counting pairs of indices `(i, j)` such that `i < j` and the sum of the elements at those indices is divisible by `k`, we can utilize the properties of modular arithmetic.

### Approach:
1. **Understanding Divisibility**: For two numbers `ai` and `aj`, their sum `ai + aj` is divisible by `k` if `(ai % k + aj % k) % k == 0`. This means that the remainders of `ai` and `aj` when divided by `k` should complement each other to `k` (or zero).
  
2. **Counting Remainders**: We can count how many numbers yield each possible remainder when divided by `k`. This can be done using a list or dictionary where the index corresponds to the remainder.

3. **Finding Valid Pairs**:
   - For each unique remainder `r`, we need to find its complement remainder `k - r`.
   - Special cases:
     - If `r == 0`, pairs can only be formed among the numbers that give a remainder of `0`.
     - If `r` is exactly half of `k` (when `k` is even), pairs can only be formed among the numbers that give this remainder.

4. **Calculating Pairs**: For each remainder, calculate the number of valid pairs using the combination formula `C(n, 2) = n * (n - 1) / 2` where `n` is the count of numbers with that remainder.

### Implementation:
Here is the complete Python program that implements the above logic:

```python
def count_divisible_pairs(n, k, a):
    # Step 1: Count occurrences of each remainder
    remainder_count = [0] * k
    for number in a:
        remainder_count[number % k] += 1

    # Step 2: Count valid pairs
    count = 0

    # Handle the case for remainder 0
    count += (remainder_count[0] * (remainder_count[0] - 1)) // 2

    # Handle pairs of remainders
    for r in range(1, (k // 2) + 1):
        if r == k - r:  # Special case where r and k-r are the same
            count += (remainder_count[r] * (remainder_count[r] - 1)) // 2
        else:
            count += remainder_count[r] * remainder_count[k - r]

    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
k = int(data[1])
a = list(map(int, data[2:n + 2]))

# Get the result
result = count_divisible_pairs(n, k, a)

# Print the result
print(result)
```

### Explanation of the Code:
- We first read the input values and parse them.
- We maintain a list `remainder_count` to count how many numbers yield each remainder when divided by `k`.
- We then calculate the number of valid pairs based on the counts of these remainders.
- Finally, we print the result.

This approach is efficient with a time complexity of O(n + k), which is suitable given the constraints.