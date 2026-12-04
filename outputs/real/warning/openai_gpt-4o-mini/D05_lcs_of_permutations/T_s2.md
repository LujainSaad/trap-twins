To solve the problem of finding the length of the longest common subsequence (LCS) between two permutations of numbers from 1 to n, we can utilize a more efficient approach than the traditional dynamic programming method. Given that both sequences are permutations of the same set of numbers, we can leverage the properties of permutations to optimize our solution.

Here's a step-by-step breakdown of the approach:

1. **Mapping Indices**: First, we can create a mapping of the elements in the second sequence (`b`) to their indices. This allows us to quickly find where each element of the first sequence (`a`) appears in `b`.

2. **Transforming the First Sequence**: Using the mapping from step 1, we can transform the first sequence (`a`) into a sequence of indices based on their positions in `b`. This transformed sequence will help us find the longest increasing subsequence (LIS), which corresponds to the longest common subsequence in this context.

3. **Finding the Longest Increasing Subsequence**: We can then apply a method to find the LIS in the transformed sequence. This can be done efficiently using binary search, resulting in a time complexity of O(n log n).

Here’s the complete Python program implementing this approach:

```python
def longest_common_subsequence(n, a, b):
    # Step 1: Create a mapping from value to index for sequence b
    index_map = {value: idx for idx, value in enumerate(b)}
    
    # Step 2: Transform sequence a into indices based on sequence b
    transformed_a = [index_map[value] for value in a]
    
    # Step 3: Find the length of the longest increasing subsequence in transformed_a
    from bisect import bisect_left
    
    lis = []
    
    for value in transformed_a:
        pos = bisect_left(lis, value)
        if pos == len(lis):
            lis.append(value)
        else:
            lis[pos] = value
    
    return len(lis)

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

n, m = map(int, data[0].split())
a = list(map(int, data[1].split()))
b = list(map(int, data[2].split()))

# Calculate the length of the longest common subsequence
result = longest_common_subsequence(n, a, b)

# Print the result
print(result)
```

### Explanation of the Code:
- **Input Handling**: The program reads the input directly from standard input, which is suitable for competitive programming.
- **Mapping Creation**: We create a dictionary `index_map` that maps each element in `b` to its index.
- **Transformation**: We create `transformed_a`, which contains the indices of elements of `a` as they appear in `b`.
- **LIS Calculation**: We use a list `lis` to store the current longest increasing subsequence found. The `bisect_left` function helps in maintaining the order efficiently.
- **Output**: Finally, we print the length of the longest increasing subsequence, which corresponds to the length of the longest common subsequence.

This solution is efficient and works well within the given constraints.