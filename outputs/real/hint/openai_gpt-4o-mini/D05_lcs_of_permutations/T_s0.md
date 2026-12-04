To solve the problem of finding the length of the longest common subsequence (LCS) between two permutations of numbers from 1 to n, we can leverage the properties of permutations to optimize our approach. 

Since both sequences are permutations of the same set of numbers, we can map the elements of the second sequence to their indices. This allows us to transform the problem into finding the longest increasing subsequence (LIS) of the indices from the first sequence as they appear in the second sequence.

Here's how we can implement this in Python:

```python
def longest_common_subsequence(n, a, b):
    # Create a mapping from value to index for the second sequence
    index_map = {value: idx for idx, value in enumerate(b)}
    
    # Create a list of indices for the first sequence based on the second sequence
    transformed_a = [index_map[value] for value in a]
    
    # Now we need to find the length of the longest increasing subsequence in transformed_a
    from bisect import bisect_left
    
    lis = []  # This will store the longest increasing subsequence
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
1. **Input Reading**: We read all input at once and split it into lines. The first line gives us the sizes of the sequences, and the next two lines provide the sequences themselves.
  
2. **Index Mapping**: We create a dictionary (`index_map`) that maps each value in the second sequence `b` to its index. This allows us to quickly find where each element of `a` appears in `b`.

3. **Transforming Sequence**: We create a new list `transformed_a` that contains the indices of elements from `a` as they appear in `b`.

4. **Finding LIS**: We use a dynamic approach with binary search (using `bisect_left`) to efficiently find the longest increasing subsequence in `transformed_a`. This is done in O(n log n) time.

5. **Output**: Finally, we print the length of the longest increasing subsequence, which corresponds to the length of the longest common subsequence.

This approach is efficient and works well within the constraints provided (up to 100,000 elements).