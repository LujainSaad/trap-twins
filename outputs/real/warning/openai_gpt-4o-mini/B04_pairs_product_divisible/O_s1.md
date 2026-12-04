To solve the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices is divisible by a given integer k, we can use a more efficient approach than the naive O(n^2) method. Instead, we can utilize the properties of modular arithmetic.

### Approach:

1. **Understanding Modulo**: For two numbers `ai` and `aj`, their sum `ai + aj` is divisible by `k` if `(ai % k + aj % k) % k == 0`. This means that the remainders of `ai` and `aj` when divided by `k` must complement each other to `k`.

2. **Counting Remainders**: We can count how many numbers fall into each remainder category when divided by `k`. This can be done using a list where the index represents the remainder.

3. **Pairing Remainders**:
   - For a remainder `r`, we need to find pairs with remainder `k - r`.
   - Special cases:
     - If `r == 0`, we can pair elements within this group.
     - If `r == k/2` (only applicable when `k` is even), we can also pair elements within this group.

4. **Calculating Pairs**: For each valid pair of remainders, we can calculate the number of pairs using combinatorial counting.

### Implementation:

Here's the complete Python program that implements the above logic:

```python
def count_divisible_pairs(n, k, a):
    # Step 1: Count occurrences of each remainder
    remainder_count = [0] * k
    
    for number in a:
        remainder = number % k
        remainder_count[remainder] += 1
    
    # Step 2: Count valid pairs
    count = 0
    
    # Pairs of elements both having remainder 0
    count += (remainder_count[0] * (remainder_count[0] - 1)) // 2
    
    # Pairs of elements with remainders r and k - r
    for r in range(1, (k // 2) + 1):
        if r == k - r:  # Special case when r and k-r are the same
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
a = list(map(int, data[2:n+2]))

# Get the result and print it
result = count_divisible_pairs(n, k, a)
print(result)
```

### Explanation of the Code:
- We first read the input values and initialize a list to count occurrences of each remainder when the numbers are divided by `k`.
- We then iterate through the list of numbers, updating our remainder counts.
- Finally, we calculate the number of valid pairs based on the counts of remainders, considering special cases for remainders of 0 and `k/2`.
- The result is printed as the final output.

This solution is efficient with a time complexity of O(n + k), which is suitable given the constraints.