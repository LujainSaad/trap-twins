To solve the problem of finding the length of the longest common subsequence (LCS) between two permutations of the numbers from 1 to n, we can leverage the properties of permutations and the concept of mapping indices.

Here's a step-by-step breakdown of the approach:

1. **Mapping Indices**: Since both sequences are permutations of the same set of numbers, we can create a mapping from the values in the second sequence to their indices. This allows us to transform the first sequence into a sequence of indices based on their positions in the second sequence.

2. **Finding the Longest Increasing Subsequence (LIS)**: Once we have transformed the first sequence into a sequence of indices, the problem of finding the LCS reduces to finding the longest increasing subsequence (LIS) of these indices. This is because an increasing sequence of indices corresponds to a valid subsequence in both original sequences.

3. **Efficient LIS Calculation**: We can compute the LIS in O(n log n) time using a dynamic programming approach with binary search (using the `bisect` module in Python).

Here is the complete Python program that implements this solution:

```python
def longest_common_subsequence(n, a, b):
    # Create a mapping from value to index for sequence b
    index_map = {value: idx for idx, value in enumerate(b)}
    
    # Transform sequence a into a sequence of indices based on sequence b
    transformed_a = [index_map[value] for value in a]
    
    # Now we need to find the length of the longest increasing subsequence in transformed_a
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

# Get the length of the longest common subsequence
result = longest_common_subsequence(n, a, b)

# Print the result
print(result)
```

### Explanation of the Code:
- We read the input values and parse them into the appropriate data structures.
- We create a mapping of the second sequence `b` to its indices.
- We transform the first sequence `a` into a list of indices based on the mapping.
- We then find the LIS of this transformed list using binary search to maintain efficiency.
- Finally, we print the length of the LIS, which corresponds to the length of the longest common subsequence.

### Complexity:
- The overall time complexity of this solution is O(n log n), which is efficient enough given the constraints (with n up to 100,000). The space complexity is O(n) due to the storage of the index mapping and the transformed list.