To solve the problem of counting pairs of indices (i, j) such that the product of the integers at those indices is divisible by a given integer k, we can utilize the properties of modular arithmetic. The key insight is that for the product \( a[i] \times a[j] \) to be divisible by \( k \), at least one of the numbers must provide the necessary factors to make the product divisible by \( k \).

Here's a step-by-step breakdown of the approach:

1. **Understanding Divisibility**: For \( a[i] \times a[j] \) to be divisible by \( k \), we can express this condition in terms of the remainders when \( a[i] \) and \( a[j] \) are divided by \( k \). Specifically, we need:
   \[
   (a[i] \mod k) \times (a[j] \mod k) \mod k = 0
   \]
   This means that the product of the remainders must be divisible by \( k \).

2. **Counting Remainders**: We can count how many numbers yield each possible remainder when divided by \( k \). This can be done using a list or dictionary to store counts of each remainder.

3. **Finding Valid Pairs**: For each unique remainder \( r1 \), we can find a corresponding remainder \( r2 \) such that:
   \[
   (r1 \times r2) \mod k = 0
   \]
   This involves checking pairs of remainders and counting how many valid pairs can be formed from the counts of those remainders.

4. **Efficiency**: Given the constraints (up to 200,000 integers), we need an efficient solution. Counting remainders and then iterating through them to find valid pairs ensures we stay within acceptable time limits.

Here is the complete Python program implementing this approach:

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

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
k = int(data[1])
a = list(map(int, data[2:n+2]))

# Calculate and print the result
result = count_divisible_pairs(n, k, a)
print(result)
```

### Explanation of the Code:
- We first read the input values and initialize a list to count occurrences of each remainder.
- We then iterate through the list of numbers, updating our remainder counts.
- Finally, we check pairs of remainders to see if their product is divisible by \( k \) and count the valid pairs accordingly.
- The result is printed at the end. 

This solution efficiently counts the pairs while adhering to the constraints provided in the problem statement.