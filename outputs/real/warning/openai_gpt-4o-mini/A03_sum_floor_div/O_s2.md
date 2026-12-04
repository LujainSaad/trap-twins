To solve the problem of calculating the sum of the floor values of \( n/i \) for \( i \) ranging from 1 to \( n \), we can leverage the properties of integer division and the behavior of the floor function.

### Key Observations:
1. The value of \( \text{floor}(n/i) \) will remain constant for several consecutive values of \( i \). Specifically, for a given \( k = \text{floor}(n/i) \), there will be a range of \( i \) values that yield the same \( k \).
2. This means that instead of calculating \( \text{floor}(n/i) \) for every \( i \) from 1 to \( n \), we can compute how many times each unique value of \( k \) appears and multiply it by \( k \).

### Steps:
1. Iterate over possible values of \( k \) starting from \( n \) down to 1.
2. For each \( k \), determine the range of \( i \) values that produce this \( k \) using the formula:
   - \( \text{floor}(n/i) = k \) implies \( \frac{n}{k+1} < i \leq \frac{n}{k} \).
3. Count how many integers \( i \) fall within this range and multiply by \( k \) to get the contribution to the sum.
4. Continue this until \( k \) reaches 1.

### Implementation:
Here is the complete Python program that implements the above logic:

```python
def floor_sum(n):
    total_sum = 0
    i = 1
    
    while i <= n:
        k = n // i  # This is the value of floor(n/i)
        # The maximum value of i that gives the same k
        max_i = n // k
        # Count how many i's give this k
        count = max_i - i + 1
        # Add to the total sum
        total_sum += k * count
        # Move to the next range
        i = max_i + 1
    
    return total_sum

# Read input
n = int(input().strip())
# Calculate and print the result
print(floor_sum(n))
```

### Explanation of the Code:
- The function `floor_sum(n)` computes the desired sum.
- We start with `i = 1` and calculate \( k \) as \( n // i \).
- We find the maximum \( i \) that still gives the same \( k \) using \( max_i = n // k \).
- The count of integers \( i \) that yield this \( k \) is \( max_i - i + 1 \).
- We then update the total sum by adding \( k \times \text{count} \).
- Finally, we update \( i \) to \( max_i + 1 \) to continue the process until \( i \) exceeds \( n \).

This approach is efficient and runs in \( O(\sqrt{n}) \) time, making it suitable for the input constraints.