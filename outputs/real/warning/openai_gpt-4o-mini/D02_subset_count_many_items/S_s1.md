To solve the problem of counting the number of ways Sara can spend her gift card on different products, we can utilize a combinatorial approach known as the "meet in the middle" technique. This is particularly effective given the constraints where the number of products \( n \) can be up to 20, allowing us to split the problem into two manageable halves.

Here's a step-by-step breakdown of the approach:

1. **Input Parsing**: Read the number of products \( n \) and the total amount \( S \). Then, read the list of product costs.

2. **Splitting the Products**: Divide the list of products into two halves. This allows us to explore combinations of products in each half separately.

3. **Generating Subset Sums**: For each half, generate all possible sums that can be formed by selecting any combination of products. This includes the possibility of selecting no products at all.

4. **Counting Valid Combinations**: For each sum generated from the first half, check how many sums from the second half can be paired with it to exactly equal \( S \). This can be efficiently done using binary search on a sorted list of sums from the second half.

5. **Output the Result**: Finally, print the total number of valid combinations modulo \( 10^9 + 7 \).

Here is the complete Python program implementing the above logic:

```python
def count_ways(n, S, costs):
    MOD = 10**9 + 7
    
    # Split costs into two halves
    half = n // 2
    first_half = costs[:half]
    second_half = costs[half:]
    
    # Function to generate all subset sums
    def generate_subset_sums(arr):
        from itertools import combinations
        subset_sums = []
        for r in range(len(arr) + 1):
            for combo in combinations(arr, r):
                subset_sums.append(sum(combo))
        return subset_sums
    
    # Generate all subset sums for both halves
    sums1 = generate_subset_sums(first_half)
    sums2 = generate_subset_sums(second_half)
    
    # Sort the second half sums for binary search
    sums2.sort()
    
    # Count valid combinations
    count = 0
    from bisect import bisect_left, bisect_right
    
    for sum1 in sums1:
        target = S - sum1
        # Count how many sums in sums2 are equal to target
        left_index = bisect_left(sums2, target)
        right_index = bisect_right(sums2, target)
        count += (right_index - left_index)
        count %= MOD
    
    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
S = int(data[1])
costs = list(map(int, data[2:n+2]))

# Calculate the number of ways
result = count_ways(n, S, costs)

# Print the result
print(result)
```

### Explanation of the Code:
- **Input Handling**: The program reads all input at once and splits it into manageable parts.
- **Subset Sum Generation**: The `generate_subset_sums` function uses combinations to create all possible sums from the product costs.
- **Binary Search**: We use `bisect_left` and `bisect_right` to efficiently count how many sums from the second half can complement a sum from the first half to reach \( S \).
- **Modulo Operation**: The result is kept within bounds using modulo \( 10^9 + 7 \).

This approach efficiently counts the valid combinations while adhering to the constraints provided.