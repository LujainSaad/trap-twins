To solve the problem of counting pairs of indices (i, j) such that the product of the integers at these indices is divisible by a given integer k, we can leverage the properties of modular arithmetic. Specifically, we can focus on the remainders of the integers when divided by k.

Here's a step-by-step breakdown of the approach:

1. **Understanding Divisibility**: For the product \( a[i] \cdot a[j] \) to be divisible by \( k \), it suffices to check that:
   \[
   (a[i] \mod k) \cdot (a[j] \mod k) \mod k = 0
   \]
   This means that the product of the remainders must be divisible by \( k \).

2. **Counting Remainders**: We can count how many numbers yield each possible remainder when divided by \( k \). This can be done using a list where the index represents the remainder.

3. **Finding Valid Pairs**: For each unique pair of remainders, we can determine if their product is divisible by \( k \). If it is, we can calculate the number of valid pairs formed by these remainders.

4. **Efficiency**: Given the constraints (up to 200,000 integers), we need an efficient solution. Counting remainders and then checking pairs of remainders allows us to avoid a direct \( O(n^2) \) approach.

Here is the complete Python program implementing this logic:

```python
def count_divisible_pairs(n, k, a):
    # Step 1: Count occurrences of each remainder when divided by k
    remainder_count = [0] * k
    for number in a:
        remainder_count[number % k] += 1
    
    # Step 2: Count valid pairs
    count = 0
    
    # Check pairs of remainders
    for r1 in range(k):
        for r2 in range(r1, k):
            if (r1 * r2) % k == 0:
                if r1 == r2:
                    # Choose 2 from remainder_count[r1]
                    count += (remainder_count[r1] * (remainder_count[r1] - 1)) // 2
                else:
                    count += remainder_count[r1] * remainder_count[r2]
    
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
- We first read the input values and parse them into integers.
- We create a list `remainder_count` to keep track of how many numbers yield each possible remainder when divided by \( k \).
- We then iterate through all pairs of remainders. If the product of two remainders is divisible by \( k \), we calculate the number of pairs that can be formed using those remainders.
- Finally, we print the total count of valid pairs.

This solution efficiently counts the pairs in \( O(k^2) \) time, which is feasible given the constraints, especially since \( k \) can be at most \( 10^9 \) but the number of unique remainders is limited to \( k \).